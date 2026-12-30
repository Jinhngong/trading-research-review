#!/usr/bin/env python3
"""Causality tests (gate S5, VAL section 3). Prototype, provisional configuration.

    python3 tests/causality.py [--impl engine] [--path DIR] [--out FILE]

Every test compares runs of one implementation with each other, or checks its output
against an assertion of VAL section 3. Synthetic data only.
"""
import argparse
import collections
from fractions import Fraction
import copy
import functools
import importlib
import inspect
import json
import multiprocessing as mp
import os
import random
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]
import runs                                     # noqa: E402
import synthetic                                # noqa: E402
import compare                                  # noqa: E402
from compare import differences                 # noqa: E402
from fixture_format import m2t, t2m             # noqa: E402

OPEN = 570
D1 = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
IDS = runs.ids()
EXEC = [s for s in IDS if "-exec" in s]
A_EXEC = ["A1-exec", "A2-exec"]
B_EXEC = [s for s in EXEC if s[0] == "B"]
PAPER = [s for s in IDS if "-paper" in s]
VERIFIED = ("G-halt", "G-notrade")
CONTEXTS = ("fill_reference", "open_position", "decision_bar", "vwap_input", "scheduled_exit",
            "opening_input", "previous_close", "band_window", "vol_window")
SAME = "idealised:same_print_as_decision"
IDEAL = "idealised:zero_latency_next_print"
SPEC = {s: runs.spec(s) for s in IDS}
RUN = None
WITH_LEDGER = False
NUMBER = re.compile(r"-?[0-9]+(\.[0-9]+)?").fullmatch      # IC-87, the form of a price


def spec_run(sid, data, level="E1", first=0, **more):
    cal = [d for d, _ in data["calendar"]]
    r = {"spec_id": sid, "overrides": {}, "history_start": cal[0], "first": cal[first],
         "last": cal[-1], "entry_level": None, "delays": None, "lambda_stop": None,
         "cost": None, "margin": None}
    if sid in EXEC:
        r.update(entry_level=level, delays=D1, cost={"scenario": "S1"},
                 margin={"scenario": "M-1x"}, lambda_stop="1" if sid[0] == "A" else None)
    r.update(more)
    return r


def sec(t):
    return None if t is None else sum(
        float(x) * k for x, k in zip(t.split(":"), (3600, 60, 1)))


def exact(t):
    """Seconds as a fraction. The ledger holds exact times."""
    return sum(Fraction(x) * k for x, k in zip(t.split(":"), (3600, 60, 1)))


def rows_of(data):
    return {(r[0], t2m(r[1])): i for i, r in enumerate(data["primary"])}


def with_rows(data, new):
    """A copy with rows replaced; None removes a row."""
    out = dict(data)
    out["primary"] = [new.get((r[0], t2m(r[1])), r) for r in data["primary"]]
    out["primary"] = [r for r in out["primary"] if r is not None]
    return out


def random_bar(rnd, d, m, near=10000):
    c = [max(100, near + rnd.randint(-900, 900)) for _ in range(4)]
    lo, hi = min(c), max(c)
    f = lambda x: "%d.%02d" % (x // 100, x % 100)
    return [d, m2t(m), f(c[1]), f(hi), f(lo), f(c[2]), rnd.randint(1, 90) * 100]


def remove(data, d, m, kind, start=None):
    """Remove one bar and class the gap. A halt gets a record that begins with it."""
    out = with_rows(data, {(d, m): None})
    if kind:
        out["gaps"] = data["gaps"] + [[d, m2t(m), kind]]
    if kind == "G-halt":
        out["halts"] = data["halts"] + [{"date": d, "start": (start or m2t(m)) + ":00",
                                         "end": m2t(m + 1) + ":00"}]
    return out


class Report:
    def __init__(self):
        self.checks, self.bad = collections.Counter(), []
        self.seen = collections.Counter()               # counts that are not checks

    def ok(self, name, good, detail=""):
        self.checks[name] += 1
        if not good:
            self.bad.append((name, str(detail)[:600]))

    def many(self, name, n, bad):
        """One check over the n ledger rows of a run. The rows are counted apart."""
        self.checks[name] += 1
        self.seen["ledger rows looked at, " + name[2:]] += n
        self.bad += [(name, str(x)[:600]) for x in bad]

    def equal(self, name, a, b, where):
        d = differences(a, b)
        self.ok(name, not d, "%s %s" % (where, d[:3]))


# ---- what is known at a time --------------------------------------------------
def upto(out, date, t, sid, held):
    """Everything in an output that is stamped at or before minute t of `date`.

    `held` is the list of minutes present that day. Notebook and code files read rows,
    not minutes: their opening inputs are complete when the first (or sixth) row is."""
    k = {"past": {x: [r for r in out[x] if r["date"] < date]
                  for x in ("sessions", "trades", "decisions", "orders")}}
    now = next((s for s in out["sessions"] if s["date"] == date), None)
    if now:
        f = []
        by_row = "-nb" in sid or "-code-" in sid
        need = 1 if sid[0] == "B" else 6
        ready = (len(held) >= need and held[need - 1] < t) if by_row else True
        if not ready:
            pass
        elif sid[0] == "B" and t >= OPEN + 1:
            f = ["Oday", "pc_status", "PC_raw", "PC", "sigma_d", "vol_window_status",
                 "A", "equity_status", "aum_read", "shares", "spy_dvol",
                 "prev_close_adjusted", "literal_aum_source"]
        elif sid[0] == "A" and t >= OPEN + (6 if "-paper" in sid else 7):
            f = ["direction", "stop", "P_ref", "R_plan", "size_rule", "A", "stop_ratio"]
        k["now"] = {x: now.get(x) for x in f}
    for i, x in enumerate(r for r in out["trades"] if r["date"] == date):
        if t2m(x["entry_bar"]) < t:
            k["entry%d" % i] = {y: x[y] for y in (
                "side", "shares", "entry_bar", "entry_ref", "entry_price", "entry_class",
                "stop", "target")}
        if x["exit_bar"] and t2m(x["exit_bar"]) < t:
            k["exit%d" % i] = {y: x[y] for y in (
                "exit_bar", "exit_ref", "exit_price", "exit_class", "exit_type",
                "result_per_share")}
    k["decisions"] = [x for x in out["decisions"] if x["date"] == date
                      and t2m(x["tau"]) * 60 + (1 if sid in EXEC else 0) <= t * 60]
    k["orders"] = []
    for x in out["orders"]:
        if x["date"] == date and x["decision_ts"] and sec(x["decision_ts"]) <= t * 60:
            k["orders"].append({y: x[y] for y in (
                "kind", "side", "shares", "decision_ts", "order_submit_ts",
                "order_live_ts", "fill_ref_bar_start_ts")})
            if x["fill_ts"] and sec(x["fill_ts"]) < t * 60:
                k["orders"][-1].update(p=x["ref_price"], at=x["fill_ts"])
    return k


def future_perturbation(rep, seed):
    """Every price, volume and non-price input after T is changed."""
    rnd = random.Random(seed)
    data = synthetic.dataset(1000 + seed, n=20,
                             trouble=("none", "verified", "mixed")[seed % 3])
    base = {s: RUN(data, spec_run(
        s, data, level=rnd.choice(["E0", "E1", "E2"] if s in A_EXEC else ["E0", "E1"]),
        overrides=runs.random_overrides(runs.spec(s), rnd) if rnd.random() < 0.5 else {}))
        for s in IDS}
    for _ in range(3):
        i = rnd.randrange(15, 20)
        d, close = data["calendar"][i]
        t = rnd.choice([rnd.randrange(OPEN + 1, t2m(close)), OPEN + 6,
                        600 + 30 * rnd.randrange(0, 5) + rnd.randrange(0, 3)])
        rep.seen["values of T"] += 1
        new = {k: random_bar(rnd, *k) for k in rows_of(data) if k[0] > d or
               k[0] == d and k[1] >= t}
        p = with_rows(data, new)
        if data["second"]:                              # a recovered bar is a bar too
            p["second"] = dict(data["second"], rows=[
                random_bar(rnd, x[0], t2m(x[1])) if x[0] > d or
                x[0] == d and t2m(x[1]) >= t else x for x in data["second"]["rows"]])
        later = [x for x, _ in data["calendar"] if x > d]
        p["ssr"] = data["ssr"] + [{"date": x, "carried": True} for x in later] + [
            {"date": d, "time": m2t(t) + ":01"}]
        p["dividends"] = data["dividends"] + [{"ex_date": x, "amount": "2.00"}
                                              for x in later if x not in
                                              {y["ex_date"] for y in data["dividends"]}]
        p["halts"] = data["halts"] + [{"date": d, "start": m2t(t) + ":01", "end": None}]
        for s in IDS:
            a = base[s]
            b = RUN(p, dict(a["run"]))
            held = sorted(m for x, m in rows_of(data) if x == d)
            rep.equal("future perturbation", upto(a, d, t, s, held), upto(b, d, t, s, held),
                      (seed, s, d, m2t(t)))


def truncation(rep, seed):
    rnd = random.Random(seed)
    data = synthetic.rare_dataset(2000 + seed, n=24) if seed >= 12 else synthetic.dataset(
        2000 + seed, n=24, trouble=("none", "verified", "mixed")[seed % 3])
    for cut in rnd.sample(range(16, 23), 2):
        d = data["calendar"][cut][0]
        short = {"calendar": data["calendar"][:cut + 1], "second": data["second"],
                 "primary": [r for r in data["primary"] if r[0] <= d],
                 "gaps": [g for g in data["gaps"] if g[0] <= d],
                 "halts": [h for h in data["halts"] if h["date"] <= d],
                 "dividends": [x for x in data["dividends"] if x["ex_date"] <= d],
                 "ssr": [x for x in data["ssr"] if x["date"] <= d]}
        for s in IDS:
            a, b = RUN(short, spec_run(s, short)), RUN(data, spec_run(s, data))
            for k in ("sessions", "trades", "decisions", "orders"):
                rep.equal("truncation", a[k], [x for x in b[k] if x["date"] <= d],
                          (seed, s, d, k))


def order_facts(o):
    return {k: o[k] for k in ("date", "kind", "side", "shares", "decision_ts",
                              "order_submit_ts", "order_live_ts", "outcome")}


def bar_perturbation(rep, seed):
    """Fill bar: open, then volume. Bar between decision and fill: every field."""
    rnd = random.Random(seed)
    data = synthetic.dataset(3000 + seed, n=22, trouble="none")
    at = rows_of(data)
    for s in EXEC:
        level = rnd.choice(["E0", "E1", "E2"] if s[0] == "A" else ["E0", "E1"])
        base = RUN(data, spec_run(s, data, level=level, first=16 if s[0] == "B" else 0))
        done = [o for o in base["orders"] if o["outcome"] == "filled" and o["decision_ts"]]
        for o in rnd.sample(done, min(3, len(done))):
            d, m = o["date"], int(sec(o["fill_ref_bar_start_ts"])) // 60
            r = base["run"]
            same_day = [order_facts(x) for x in base["orders"] if x["date"] == d]
            row = data["primary"][at[d, m]]
            lo = "%.2f" % (float(row[4]) - 0.37)
            for name, bar in (("open", row[:2] + [lo, row[3], lo] + row[5:]),
                              ("volume", row[:6] + [row[6] + 700])):
                b = RUN(with_rows(data, {(d, m): bar}), r)
                now = [order_facts(x) for x in b["orders"] if x["date"] == d]
                if s[0] == "A":                         # its exits may move
                    now, want = now[:1], same_day[:1]
                else:                                   # later B decisions read this bar
                    n = 1 + max(i for i, x in enumerate(same_day)
                                if x["decision_ts"] == o["decision_ts"])
                    now, want = now[:n], same_day[:n]
                rep.equal("fill-bar perturbation, %s" % name, want, now, (seed, s, d, m))
            if level == "E0":                           # no bar between
                continue
            # the bar between: every field, unless a later B decision reads it in VWAP
            mid = random_bar(rnd, d, m - 1)
            b = RUN(with_rows(data, {(d, m - 1): mid}), r)
            if s[0] == "A":
                x = [[t for t in y["trades"] if t["date"] == d] for y in (base, b)]
                rep.equal("intervening-bar perturbation", x[0], x[1], (seed, s, d))
            pick = lambda y: [q for q in y["orders"] if q["date"] == d and q["decision_ts"]
                              and q["decision_ts"] <= o["decision_ts"]]
            rep.equal("intervening-bar perturbation", pick(base), pick(b), (seed, s, d))
            entry = lambda y: [{k: t[k] for k in ("side", "shares", "entry_bar",
                                                  "entry_price")} for t in y["trades"]
                               if t["date"] == d and t2m(t["entry_bar"]) <= m]
            rep.equal("intervening-bar perturbation", entry(base), entry(b), (seed, s, d))


def delay_boundary(rep, seed):
    if seed:
        return
    data = synthetic.dataset(1, n=17, trouble="none")
    for s in EXEC:
        for level in ("E1", "E2") if s[0] == "A" else ("E1",):
            for parts, good in ((("57", "1", "1", "1"), False), (("0", "0", "0", "0"), False),
                                (("60", "0", "0", "1"), False), (("-1", "1", "1", "1"), False),
                                (("56.999", "1", "1", "1"), True),
                                (("0", "0", "0", "0.001"), True)):
                dl = dict(zip(("feed", "wait", "proc", "tx"), parts))
                o = RUN(data, spec_run(s, data, level=level, delays=dl))
                want = "completed" if good else "refused"
                rep.ok("delay boundary", o["status"] == want and
                       (good or o["refusal"] == "delay_condition"), (s, level, parts))
        a, b = [RUN(data, spec_run(s, data, delays=dict(D1, feed=f))) for f in ("1", "50")]
        rep.equal("any admissible delay gives the same prices",
                  [{k: v for k, v in t.items()} for t in a["trades"]], b["trades"], s)


def session(o, d):
    return next(s for s in o["sessions"] if s["date"] == d)


def gap_classes(rep, seed):
    """Fill reference, open position, opening input, previous close, lifetime rule."""
    rnd = random.Random(seed)
    data = synthetic.dataset(4000 + seed, n=20, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    for s in EXEC:
        i0 = 16 if s[0] == "B" else 0
        base = RUN(data, spec_run(s, data, first=i0))
        opened = [o for o in base["orders"] if o["kind"] == "open"]
        if not opened:
            continue
        o = rnd.choice(opened)
        d, m = o["date"], int(sec(o["fill_ref_bar_start_ts"])) // 60
        r = spec_run(s, data, first=cal.index(d))
        got = {}
        for k in ("G-halt", "G-notrade", "G-data", None):
            x = RUN(remove(data, d, m, k), dict(r, last=d))
            q = [y for y in x["orders"] if y["kind"] == "open" and
                 y["fill_ref_bar_start_ts"] == o["fill_ref_bar_start_ts"]]
            got[k] = x
            rep.ok("gap class", len(q) == 1 and q[0]["fill_ts"] is None and
                   q[0]["outcome"] == {"G-halt": "unobservable", "G-notrade": "expired"
                                       }.get(k, "data_quality_unresolved") and
                   (session(x, d)["status"] == "unpriced") == (k != "G-notrade"),
                   (seed, s, d, k, q))
        if WITH_LEDGER:                                  # one bar gone, whatever its class
            for k in ("G-halt", "G-notrade", "G-data", None):
                x = RUN(remove(data, d, m, k), dict(r, last=d), ledger=True)
                q = [y for y in x["log"] if (y["date"], y["minute"], y["kind"]) ==
                     (d, m, "missing_bar")]
                rep.ok("no silent fallback: one missing bar is logged with its class",
                       len(q) == 1 and q[0]["gap_class"] == k, (seed, s, d, k, q))
        clean = copy.deepcopy((got["G-data"], got[None]))
        for y in clean:
            for q in y["orders"]:
                q["gap_class"] = q["gap_class"] and "x"
            y["run"] = None
        rep.equal("no class counts as G-data", clean[0], clean[1], (seed, s, d))
        for k, rule in (("G-halt", "SG-reopen"), ("G-notrade", "SG-nextbar")):
            for lr in ("F-AX3", "SG-reopen", "SG-nextbar"):
                x = RUN(remove(data, d, m, k), dict(r, last=d, overrides={"lifetime_rule": lr}))
                for q in x["orders"]:
                    if q["kind"] != "open" or q["fill_ts"] is None:
                        continue
                    late = sec(q["fill_ts"]) >= sec(q["fill_ref_bar_start_ts"]) + 60
                    rep.ok("lifetime rule", not late or q["lifetime_rule"] == lr == rule
                           and sec(q["fill_ts"]) < sec(q["entry_expiry_ts"]),
                           (seed, s, d, k, lr, q))
    for s in A_EXEC + [p for p in PAPER if p[0] == "A"]:
        base = RUN(data, spec_run(s, data))
        held = [t for t in base["trades"] if t["exit_bar"] and
                t2m(t["exit_bar"]) - t2m(t["entry_bar"]) > 1]
        for t in rnd.sample(held, min(2, len(held))):
            d = t["date"]
            m = rnd.randrange(t2m(t["entry_bar"]) + 1, t2m(t["exit_bar"]))
            r = dict(spec_run(s, data, first=cal.index(d)), last=d)
            for k in ("G-halt", "G-notrade", "G-data", None):
                x = session(RUN(remove(data, d, m, k), r), d)
                if k in VERIFIED:
                    flag = {"G-halt": "carried_through_halt"}.get(k, "carried_through_notrade")
                    rep.ok("gap in an open position", x["status"] == "priced" and
                           flag in x["flags"], (seed, s, d, m, k, x["flags"]))
                else:
                    rep.ok("gap in an open position", x["status"] == "unpriced" and
                           x["unpriced_context"] == ["open_position"], (seed, s, d, m, k))
    d, before = cal[17], cal[16]
    for s in EXEC + PAPER:
        r = dict(spec_run(s, data, first=17), last=d)
        need = [OPEN] if s[0] == "B" else range(OPEN, OPEN + (6 if s in PAPER else 5))
        last = t2m(data["calendar"][16][1]) - 1
        for where, day, m in [("opening_input", d, m) for m in need] + (
                [("previous_close", before, last)] if s[0] == "B" else []):
            for k in ("G-halt", "G-notrade", "G-data", None):
                x = session(RUN(remove(data, day, m, k), r), d)
                if k in VERIFIED:
                    good = x["status"] == "priced" and (
                        x["pc_status"] == "carried" if where == "previous_close" else
                        x["net"] == 0 and "no_trade_opening_verified" in x["flags"])
                else:
                    good = x["status"] == "unpriced" and x["net"] is None and \
                        where in x["unpriced_context"]
                rep.ok("opening input and previous close", good, (seed, s, where, m, k, x))


def cut(data, d, classes, halts=()):
    """Remove minutes of a day: {minute: class}. Halt records are given apart."""
    out = with_rows(data, {(d, m): None for m in classes})
    out["gaps"] = data["gaps"] + [[d, m2t(m), k] for m, k in classes.items() if k]
    out["halts"] = data["halts"] + [
        {"date": d, "start": m2t(a) + ":00", "end": None if b is None else m2t(b) + ":00"}
        for a, b in halts]
    return out


def leaves(o, d, entry):
    """(case or bar of the exit, session) of the trade that entered at `entry`."""
    t = [x for x in o["trades"] if x["date"] == d and x["entry_bar"] == m2t(entry)]
    return (t[-1] if t else None), session(o, d)


def same_bar_cases(rep, seed):
    """Cases 7a, 7b and 7c of VAL 3, assertion 7, and the cases next to each of them. The
    expected outcome is stated here from SPEC 2.5 and 2.6; output_assertions() then tests
    every condition of the case. IC-83: provisional, not approved."""
    rnd = random.Random(seed)
    data = synthetic.dataset(4500 + seed, n=20, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    ends = {d: t2m(c) for d, c in data["calendar"]}
    at = rows_of(data)
    flat = lambda d, m, c: [d, m2t(m), c, c, c, c, 100]   # touches no level but its own
    for s in EXEC + PAPER:
        i0 = 16 if s[0] == "B" else 0
        for level in (("E0", "E1") + (("E2",) if s[0] == "A" else ()) if s in EXEC else (None,)):
            kw = {"level": level} if level else {}
            base = RUN(data, spec_run(s, data, first=i0, **kw))
            pool = [t for t in base["trades"] if t["exit_type"] != "through_stop" and
                    t2m(t["entry_bar"]) + 3 < ends[t["date"]] - 1]
            for t in rnd.sample(pool, min(2, len(pool))):
                d, m, end = t["date"], t2m(t["entry_bar"]), ends[t["date"]]
                day = data
                if s[0] == "B":                          # no decision may lie after the
                    end = min(end, m + rnd.randrange(8, 30))    # entry: an early close
                    day = dict(data, calendar=[[x, m2t(end) if x == d else y]
                                               for x, y in data["calendar"]])
                last, w = end - 1, (seed, s, level, t["date"], t["entry_bar"])
                row = list(data["primary"][at[d, m]])
                if s[0] == "A":                          # an entry bar that touches no level
                    row = flat(d, m, row[2])
                clean = with_rows(day, {(d, m): row})
                run = lambda x: (lambda q: (q, output_assertions(rep, x, q["run"], q))[0])(
                    RUN(x, dict(spec_run(s, x, first=cal.index(d), **kw), last=d)))
                gone = {x: "G-notrade" for x in range(m + 1, end)}
                name = "7a and next to it: "

                def expect(what, x, good):
                    tr, se = leaves(run(x), d, m)
                    rep.ok(name + what, tr is not None and good(tr, se), w + (what, tr, se))

                carried = lambda bar: lambda q, se: (
                    q["exit_type"] == "scheduled" and q["exit_bar"] == m2t(bar) and
                    "scheduled_exit_carried" in q["flags"] and
                    q["exit_class"] == "conditional_bar_scenario" and
                    se["status"] == "priced")
                nothing = lambda flag, ctx: lambda q, se: (
                    q["exit_bar"] is None and se["status"] == "unpriced" and
                    flag in se["flags"] and se["unpriced_context"] == [ctx])
                expect("nothing trades after the entry: exit in its bar", cut(clean, d, gone),
                       carried(m))
                mid = rnd.randrange(m + 1, last - 1)
                stop = rnd.randrange(mid + 1, last)
                if s[0] == "A":                          # what the entry's bar reached comes first
                    side, S, T, o = t["side"], t["stop"], t["target"], float(row[2])
                    reach = lambda *p: with_rows(cut(clean, d, gone), {(d, m): [
                        d, m2t(m), row[2], "%.4f" % max(p + (o,)), "%.4f" % min(p + (o,)),
                        row[2], 100]})
                    left = lambda kind, p, both: lambda q, se: (
                        q["exit_type"] == kind and q["exit_bar"] == m2t(m) and
                        abs(q["exit_ref"] - p) < 1e-9 and se["status"] == "priced" and
                        ("ambiguous_bar" in q["flags"]) == both)
                    if min(S, T) > 1:
                        near, far = S - side * 0.1, T + side * 0.1
                        expect("nothing after, the stop reached: exit at the stop",
                               reach(near), left("stop", S, False))
                        expect("nothing after, the target reached: exit at the target",
                               reach(far), left("target", T, False))
                        expect("nothing after, both reached: exit at the stop",
                               reach(near, far), left("stop", S, True))
                        if s in EXEC:
                            for p, how in ((S - side * 0.5, "beyond"), (S, "exactly at")):
                                x = with_rows(cut(clean, d, gone), {
                                    (d, m): flat(d, m, "%.4f" % p)})
                                expect("nothing after a fill %s the stop: no exit price" % how,
                                       x, nothing("data_quality_unresolved", "fill_reference"))
                        # a level reached in a later bar, long before the scheduled exit: with
                        # nothing after that bar, and with a quiet bar for every later minute
                        alone = cut(clean, d, {y: c for y, c in gone.items() if y != mid})
                        quiet = with_rows(clean, {(d, y): flat(d, y, row[2])
                                                  for y in range(m + 1, end)})
                        for x, how in ((alone, "nothing after it"), (quiet, "quiet bars after it")):
                            for kind, p, more in (("stop", S, (near,)), ("target", T, (far,)),
                                                  ("stop", S, (near, far))):
                                bar = [d, m2t(mid), row[2], "%.4f" % max(more + (o,)),
                                       "%.4f" % min(more + (o,)), row[2], 100]
                                expect("a level reached in a later bar, %s: exit there" % how,
                                       with_rows(x, {(d, mid): bar}),
                                       lambda q, se, kind=kind, p=p, both=len(more) == 2: (
                                           q["exit_type"] == kind and q["exit_bar"] == m2t(mid)
                                           and abs(q["exit_ref"] - p) < 1e-9 and
                                           "scheduled_exit_carried" not in q["flags"] and
                                           ("ambiguous_bar" in q["flags"]) == both))
                expect("a halt that ends before the close, then no trade: exit in its bar",
                       cut(clean, d, {**gone, **{x: "G-halt" for x in range(mid, stop)}},
                           [(mid, stop)]), carried(m))
                # one later bar takes the exit away, wherever it lies
                for k in sorted({m + 1, mid, last - 1}):
                    x = cut(clean, d, {y: c for y, c in gone.items() if y != k})
                    x = with_rows(x, {(d, k): flat(d, k, row[5] if s[0] == "B" else row[2])})
                    expect("one later bar: the exit is there", x, carried(k))
                x = with_rows(cut(clean, d, {y: c for y, c in gone.items() if y != last}),
                              {(d, last): flat(d, last, row[2])})
                expect("the last bar exists: an ordinary scheduled exit", x, lambda q, se: (
                    q["exit_bar"] == m2t(last) and q["exit_type"] == "scheduled" and
                    "scheduled_exit_carried" not in q["flags"]))
                for k in sorted({m + 1, mid, last}):     # one minute that is not verified
                    for c in ("G-data", None):
                        ctx = "open_position" if s[0] == "A" and k < last else "scheduled_exit"
                        expect("one unverified minute: no return", cut(
                            clean, d, {**gone, k: c}), nothing("data_quality_unresolved", ctx))
                expect("a halt in force at the close: no return", cut(
                    clean, d, {**gone, **{x: "G-halt" for x in range(mid, end)}}, [(mid, None)]),
                    nothing("execution_unobservable", "scheduled_exit"))
                x = cut(clean, d, gone)                  # IC-91: provisional, not approved
                x["halts"] = x["halts"] + [{"date": d, "start": m2t(last) + ":30",
                                            "end": None}]
                expect("a halt that begins inside the last minute: by its class", x,
                       carried(m))
                x = with_rows(clean, {(d, last): flat(d, last, row[2])})
                if s[0] == "A":                          # no bar after the entry reaches a level
                    x = with_rows(x, {(d, y): flat(d, y, row[2]) for y in range(m + 1, last)})
                x = dict(x, halts=x["halts"] + [{"date": d, "start": m2t(last) + ":30",
                                                 "end": None}])
                expect("the same halt when the last bar exists: that bar's close", x,
                       lambda q, se: (           # IC-91, second half: provisional too
                           q["exit_bar"] == m2t(last) and q["exit_type"] == "scheduled" and
                           "scheduled_exit_carried" not in q["flags"] and
                           se["status"] == "priced"))
                expect("a halt record that does not cover the minute: no return",
                       cut(clean, d, {**gone, mid: "G-halt"}), nothing(
                           "data_quality_unresolved",
                           "open_position" if s[0] == "A" else "scheduled_exit"))


def extended_levels(rep, data, s, r, d, last, w, o):
    """An extended fill in the last bar of the day. The bar is written by hand: four equal
    prices, then one that reaches the stop, the target, both, or trades at the target and
    not through it, and one that opens exactly at the stop."""
    put = lambda *p: with_rows(data, {(d, last): [
        d, m2t(last), o, "%.4f" % max(p + (float(o),)), "%.4f" % min(p + (float(o),)), o, 100]})

    def one_trade(x):
        q = RUN(x, r)
        output_assertions(rep, x, r, q)
        return next((t for t in q["trades"] if t["entry_bar"] == m2t(last)), None)
    t = one_trade(put())
    if t is None:
        return
    side, S = t["side"], t["stop"]
    if s[0] == "A" and side * (float(o) - S) <= 0.11:
        return
    plain = lambda t: t["exit_type"] == "scheduled" and t["exit_bar"] == m2t(last)
    rep.ok("7b: a bar of four equal prices, the trade loses its costs", plain(t) and
           t["exit_ref"] == t["entry_ref"] and (t["net"] is None or t["net"] < 0), w + (t,))
    if s[0] != "A" or min(S, t["target"]) <= 1:
        return
    T, near, far = t["target"], S - side * 0.1, t["target"] + side * 0.1
    for what, p, kind, ref, both in (
            ("the stop reached", (near,), "stop", S, False),
            ("the target reached", (far,), "target", T, False),
            ("both reached", (near, far), "stop", S, True)):
        t = one_trade(put(*p))
        rep.ok("next to 7b: a level reached in the fill bar takes the trade out", t is not None
               and t["exit_type"] == kind and t["exit_bar"] == m2t(last) and
               abs(t["exit_ref"] - ref) < 1e-9 and ("ambiguous_bar" in t["flags"]) == both,
               w + (what, t))
    t = one_trade(put(T))
    rep.ok("7b: a trade at the target and not through it is no exit", t is not None and
           plain(t), w + (t,))
    t = one_trade(with_rows(data, {(d, last): [d, m2t(last)] + ["%.4f" % S] * 4 + [100]}))
    rep.ok("next to 7b: an extended fill exactly at the stop has no exit price",
           t is not None and t["exit_bar"] is None, w + (t,))


def extended_cases(rep, seed):
    """7b and 7c: an order that waits for the next bar, by class, rule and landing bar."""
    rnd = random.Random(seed)
    data = synthetic.dataset(4700 + seed, n=20, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    ends = {d: t2m(c) for d, c in data["calendar"]}
    rules = [("G-halt", {"lifetime_rule": "SG-reopen"}),
             ("G-notrade", {"lifetime_rule": "SG-nextbar"}),
             ("G-notrade", {"notrade_record": "nextbar_fill"})]
    for s in EXEC + [p for p in PAPER if p[0] == "B"]:
        i0 = 16 if s[0] == "B" else 0
        for level in ("E0", "E1") if s in EXEC else (None,):
            kw = {"level": level} if level else {}
            base = RUN(data, spec_run(s, data, first=i0, **kw))
            if s in EXEC:
                opened = [(o["date"], int(sec(o["fill_ref_bar_start_ts"])) // 60)
                          for o in base["orders"] if o["kind"] == "open"]
            else:
                opened = [(t["date"], t2m(t["entry_bar"])) for t in base["trades"]]
            seen_day, first = set(), []
            for d, m in opened:                          # the first opening order of a day
                if d not in seen_day and m + 32 < ends[d]:
                    first.append((d, m))
                seen_day.add(d)
            for d, m in rnd.sample(first, min(2, len(first))):
                last, w = ends[d] - 1, (seed, s, level, d, m2t(m))
                dec_tau = None                           # paper B: the decision after the gap
                if s in PAPER:
                    dec_tau = m + 1 + 30
                lands = {"on the last bar": last, "one bar before the last": last - 1}
                if dec_tau:
                    lands["on the bar the next decision reads"] = dec_tau - 1
                    lands["one bar before that"] = dec_tau - 2
                for where, x in lands.items():
                    for k, ov in rules + [("G-halt", {}), ("G-notrade", {})]:
                        gone = {y: k for y in range(m, x)}
                        p = cut(data, d, gone, [(m, x)] if k == "G-halt" else ())
                        o = RUN(p, dict(spec_run(s, p, first=cal.index(d), overrides=ov, **kw),
                                        last=d))
                        output_assertions(rep, p, o["run"], o)
                        got = [t for t in o["trades"] if t["entry_bar"] == m2t(x) and
                               t["entry_class"] == "next_bar_open_proxy"]
                        same = [t for t in got if t["exit_bar"] == t["entry_bar"]]
                        z = w + (where, k, ov, o["trades"])
                        if s in PAPER and not any(       # the carried price opens nothing
                                x["tau"] == m2t(m + 1) and x["action"].startswith("open")
                                for x in o["decisions"]):
                            continue
                        late = [t for t in same if t["exit_type"] not in ("stop", "target")]
                        # a paper file sends no order into a halt (IC-20); at E0 the halt
                        # that begins at the fill bar is known at the decision (IC-17)
                        halted = k == "G-halt" and (s in PAPER or level == "E0")
                        if not ov or halted:             # expired, unobservable or not sent
                            rep.ok("7b, 7c and next to them: no extended lifetime, no fill",
                                   not got, z)
                        elif where == "on the last bar":
                            extended_levels(rep, p, s, o["run"], d, x, z[:-1],
                                            data["primary"][rows_of(data)[d, m]][2])
                            rep.ok("7b: the fill and the scheduled exit share the last bar",
                                   len(got) == 1 and (late == got or not late and
                                   got[0]["exit_type"] in ("stop", "target", "through_stop") or
                                   got[0]["exit_bar"] is None), z)
                            rep.seen["7b built"] += len(late)
                        elif where == "on the bar the next decision reads":
                            rep.ok("7c: only a signal exit may share the fill bar", all(
                                t["exit_type"] == "signal" for t in late), z)
                            rep.seen["7c built"] += len(late)
                        else:
                            rep.ok("7b, 7c and next to them: a later bar exists, no exit in "
                                   "the fill bar", not late, z)


def exception_is_narrow(rep, seed):
    """The exception itself. Take an exit that each case lets through, break one condition
    at a time in the data, the run or the output, and the test must refuse it."""
    rnd = random.Random(seed)
    data = synthetic.dataset(4900 + seed, n=20, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    ends = {d: t2m(c) for d, c in data["calendar"]}

    def check_one(case, s, d, bar, p, r):
        o = RUN(p, r)
        t = [x for x in o["trades"] if x["date"] == d and x["entry_bar"] == x["exit_bar"] ==
             m2t(bar) and x["exit_type"] not in ("stop", "target", "through_stop")]
        if not t:
            return
        t, last = t[0], ends[d] - 1
        ask = lambda t=t, p=p, r=r, o=o: same_bar_case(r, p, t, bar, bar, o)
        rep.ok("the exception: let through as it stands", ask() == case, (s, d, t))
        row = next(x for x in data["primary"] if x[0] == d and x[1] == m2t(bar))
        cl = lambda m, k: dict(p, gaps=[[x, y, k if (x, y) == (d, m2t(m)) else z]
                                        for x, y, z in p["gaps"]])
        wrong = {"another price": ask(t=dict(t, exit_ref=t["exit_ref"] + 0.01)),
                 "a stop": ask(t=dict(t, exit_type="through_stop")),
                 "a target priced at the close": ask(t=dict(t, exit_type="target"))}
        if s[0] == "A":
            h, l, side = float(row[3]), float(row[4]), t["side"]
            wrong.update({
                "the bar reached the stop": ask(t=dict(t, stop=l if side == 1 else h)),
                "the bar reached the target": ask(t=dict(
                    t, target=(h if side == 1 else l) - side * 0.02)),
                "a fill beyond the stop": ask(t=dict(t, stop=t["entry_ref"] + side * 0.5))})
        if case == "7a":
            wrong.update({
                "no flag": ask(t=dict(t, flags=[])),
                "another class": ask(t=dict(t, exit_class="scheduled_close")),
                "called a signal exit": ask(t=dict(t, exit_type="signal")),
                "one minute is a data gap": ask(p=cl(rnd.randrange(bar + 1, last), "G-data")),
                "one minute has no class": ask(p=cl(rnd.randrange(bar + 1, last + 1), None)),
                "the last minute is a halt": ask(p=dict(
                    cl(last, "G-halt"), halts=p["halts"] + [
                        {"date": d, "start": m2t(last) + ":00", "end": None}])),
                "a halt with no record": ask(p=cl(bar + 1, "G-halt")),
                "a later bar in the file": ask(p=dict(p, primary=p["primary"] + [
                    [d, m2t(rnd.randrange(bar + 1, last + 1))] + row[2:]])),
                "a later bar in the second source": ask(p=dict(p, second={
                    "adjusted": False, "convention_proof": True, "rows": [
                        [d, m2t(rnd.randrange(bar + 1, last + 1))] + row[2:]]}))})
        else:
            wrong.update({
                "no extended lifetime in the run": ask(r=dict(r, overrides={})),
                "an entry that was not extended": ask(t=dict(t, entry_class=SAME)),
                "flagged as carried": ask(t=dict(t, flags=["scheduled_exit_carried"])),
                "another exit class": ask(t=dict(t, exit_class="conditional_bar_scenario"))})
            if s in EXEC:
                wrong["no such order"] = ask(o=dict(o, orders=[]))
                wrong["a signal exit in an -exec file"] = ask(t=dict(t, exit_type="signal"))
        if case == "7c":
            wrong["no decision ends that bar"] = ask(o=dict(o, decisions=[
                x for x in o["decisions"] if x["tau"] != m2t(bar + 1)]))
            wrong["the decision did not close"] = ask(o=dict(o, decisions=[
                dict(x, action="none") for x in o["decisions"]]))
        for k, got in wrong.items():
            rep.ok("the exception: refused when one condition fails", got is None,
                   (case, s, k, got))
        rep.seen["conditions broken one at a time, case " + case] += len(wrong)

    for s in EXEC + PAPER:
        base = RUN(data, spec_run(s, data, first=16 if s[0] == "B" else 0))
        for t in base["trades"][:6]:
            d, m = t["date"], t2m(t["entry_bar"])
            last = ends[d] - 1
            r = dict(spec_run(s, data, first=cal.index(d)), last=d)
            if s[0] == "A" or last - m <= 32:
                check_one("7a", s, d, m, cut(data, d, dict.fromkeys(
                    range(m + 1, last + 1), "G-notrade")), r)
            if s[0] == "A" and s in PAPER:
                continue
            ext = dict(r, overrides={"lifetime_rule": "SG-nextbar"})
            check_one("7b", s, d, last, cut(data, d, dict.fromkeys(
                range(m, last), "G-notrade")), ext)
            if s in PAPER and m + 30 < last:
                check_one("7c", s, d, m + 30, cut(data, d, dict.fromkeys(
                    range(m, m + 30), "G-notrade")), ext)


def windows(rep, seed):
    rnd = random.Random(seed)
    data = synthetic.dataset(5000 + seed, n=34, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    g = 2 + rnd.randrange(0, 2)                         # the session with the gap
    tau = 600 + 30 * rnd.randrange(0, 12)
    last = t2m(data["calendar"][g][1]) - 1
    for s in [x for x in IDS if x[0] == "B" and "-code-" not in x]:
        b2 = s.startswith("B2")
        for m, what in ((tau - 1, "band"), (OPEN, "band"), (last, "vol")):
            if what == "vol" and not b2:
                continue
            k = rnd.choice(["G-halt", "G-notrade", "G-data", None])
            p = remove(data, cal[g], m, k)
            r = spec_run(s, data, first=17)
            a, b = RUN(data, r), RUN(p, r)
            reach = {cal[j] for j in range(17, len(cal)) if j - g <= (15 if what == "vol" else 14)}
            for x, y in zip(a["sessions"], b["sessions"]):
                hit = x["date"] in reach
                w = (seed, s, x["date"], m2t(m), k)
                if what == "vol":
                    st = y["vol_window_status"]
                    want = "complete" if not hit or k in VERIFIED else "unresolved"
                    rep.ok("historical windows", st == want, w + (st, want))
                    if hit and k not in VERIFIED:
                        opened = any(t["date"] == x["date"] for t in b["trades"])
                        rep.ok("historical windows", (y["status"] == "unpriced") == opened
                               or "equity_unknown" in y["flags"], w)
                    if not hit:
                        rep.ok("historical windows", y["sigma_d"] == x["sigma_d"], w)
                elif k not in VERIFIED and hit:
                    rep.ok("historical windows", y["status"] == "unpriced" and
                           "band_window" in y["unpriced_context"], w + (y,))
            if what == "band":
                q = lambda o: {(z["date"], z["tau"]): z for z in o["decisions"]}
                qa, qb = q(a), q(b)
                for key in set(qa) & set(qb):
                    if key[0] not in reach:             # older than the last slot
                        rep.ok("a bar older than the last slot has no effect",
                               qa[key]["sigma"] == qb[key]["sigma"], (seed, s, key))
                    elif k in VERIFIED and (m == OPEN or t2m(key[1]) == m + 1):
                        rep.ok("historical windows", qb[key]["band_window_status"] ==
                               "substituted" and [cal[g], k.replace("G-", "absent_")] in
                               qb[key]["passed_over"], (seed, s, key, qb[key]))


def equity_state(rep, seed):
    rnd = random.Random(seed)
    data = synthetic.dataset(6000 + seed, n=26, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    for s in EXEC + PAPER:
        first = 16 if s[0] == "B" else 0
        g = first + rnd.randrange(1, 6)
        p = remove(data, cal[g], OPEN, "G-data")
        o = [RUN(p, spec_run(s, p, first=first), test_inputs={"A_0": a})
             for a in ("100000", "250000")]
        full = [RUN(data, spec_run(s, data, first=first), test_inputs={"A_0": a})
                for a in ("100000", "250000")]
        pick = lambda y, k, late: [x for x in y[k] if (x["date"] > cal[g]) == late]
        for k in ("sessions", "trades", "orders", "decisions"):
            rep.equal("equity state: nothing later depends on A_0", pick(o[0], k, True),
                      pick(o[1], k, True), (seed, s, k))
        early = [pick(y, "trades", False) for y in o]
        rep.equal("equity state: A_0 changes no price before the gap",
                  *[[{k: v for k, v in t.items() if k not in (
                      "shares", "net", "R_budget", "adv_net", "account_risk",
                      "entry_participation", "exit_participation")} for t in y] for y in early],
                  (seed, s))
        for x, y in zip(*early):
            rep.ok("equity state: every size before the gap changes with A_0",
                   x["shares"] < y["shares"], (seed, s, x["date"]))
        for x in pick(o[0], "trades", True):
            rep.ok("equity state: no size after an unpriced session",
                   x["shares"] is None and x["net"] is None, (seed, s, x["date"]))
        for x in pick(o[0], "sessions", True):
            rep.ok("equity state: only zeros after an unpriced session",
                   x["ret"] in (0, None) and x["equity_status"] == "unknown" and
                   x["A"] is None, (seed, s, x))
        a, b = pick(full[0], "trades", True), pick(full[1], "trades", True)
        rep.ok("equity state: with the gap removed every size is formed",
               all(x["shares"] is not None for x in a) and
               (not a or [x["shares"] for x in a] != [x["shares"] for x in b]), (seed, s))


def adjusted_source(rep, seed):
    data = synthetic.dataset(7000 + seed, n=22, trouble="mixed")
    second = [[r[0], r[1]] + ["%.2f" % (float(x) / 2) for x in r[2:6]] + [r[6]]
              for r in synthetic.dataset(7000 + seed, n=22, trouble="none")["primary"]]
    for s in IDS:
        out = []
        for sec_ in (None, {"adjusted": True, "convention_proof": True, "rows": second},
                     {"adjusted": False, "convention_proof": False, "rows": second}):
            p = dict(data, second=sec_,
                     gaps=[g for g in data["gaps"] if g[2] != "G-notrade"])
            out.append(RUN(p, spec_run(s, p)))
        for x in out[1:]:
            rep.equal("an adjusted or unproven second source is never read",
                      out[0]["sessions"], x["sessions"], (seed, s))


# IC-80: a volume is a JSON integer above zero. None of these is one.
NO_VOLUME = (("zero", 0), ("negative", -100), ("true", True), ("a decimal point", 1000.0),
             ("a fraction", 1000.5), ("a string", "1000"), ("null", None))
FLAGS = (("adjusted", True, True), ("unproven", False, False), ("adjusted and unproven", True,
                                                                False))


def steady_days():
    """Fifteen quiet days, then four on which the price leaves the band after 09:45 and stays
    there. Strategy A enters at 100.00 with its stop at 99.00 and its target at 110.00 and
    holds to the close; Strategy B enters at the first decision."""
    days, bars = synthetic.calendar("2099-01-05", 19), []
    for i, (d, _) in enumerate(days):
        top = ("100.00", "102.00", "104.00", "107.00", "109.50")[max(0, i - 14)]
        for m in range(570, 960):
            o = h = l = c = "100.00" if m < 585 else top
            if m == 585:
                o = l = "100.00"
            elif m == 570:
                o, h, l, c = "99.80", "100.00", "99.00", "99.90"
            elif m < 575:
                l = c = o = "99.90"
            bars.append([d, "%02d:%02d" % divmod(m, 60), o, h, l, c, 1000])
    return {"calendar": days, "primary": bars, "second": None, "gaps": [], "halts": [],
            "dividends": [], "ssr": []}


def second_source(rep, seed):
    """IC-63, IC-80, IC-92. A second source that cannot be used is not read, whatever its
    rows hold. A usable one with an invalid price is another case, and one with an invalid
    volume stops the program. Minute 09:36 is missing on the last four days: under Strategy
    A a position is open then, under Strategy B it is an input of every VWAP. Its class is
    G-data on one day and G-notrade on the next, where a usable source contradicts it."""
    data = steady_days()
    held, spare, gone = rows_of(data), [], {}
    for i, (d, _) in enumerate(data["calendar"]):
        spare.append(list(data["primary"][held[d, 576]]))
        if i >= 15:
            gone[d] = ("G-data", "G-notrade")[(i + seed) % 2]
            data = remove(data, d, 576, gone[d])
    above = [r[:5] + ["%.2f" % (float(r[3]) + 1)] + r[6:] for r in spare]
    held = [("a sound bar", "", spare), ("an invalid price", "", above),
            ("rows of another form", "", [["x"], [], None, 7])]
    held += [("an invalid volume", what, [r[:6] + [v] for r in spare]) for what, v in NO_VOLUME]

    def go(s, adj=None, proof=None, rows=None):
        x = data if rows is None else dict(data, second={
            "adjusted": adj, "convention_proof": proof, "rows": rows})
        try:
            return RUN(x, spec_run(s, x))
        except Exception as e:
            return "stopped: " + type(e).__name__
    for s in IDS:
        none = go(s)
        for k, (what, form, rows) in enumerate(held):
            for j, (kind, adj, proof) in enumerate(FLAGS):
                if k < 2 or (k + j + seed) % 3 == 0:
                    x = go(s, adj, proof, rows)
                    rep.ok("an unusable second source is not read: %s, %s" % (kind, what),
                           x == none and none["status"] == "completed",
                           (seed, s, form, str(x)[:80]))
            if form:                                    # one bad row is enough: at the missing
                d, i = spare[3][0], (k + seed) % 3      # minute, beside a delivered bar, or
                bad = [rows[-1], rows[3], [d, "08:00"] + rows[3][2:]][i]    # before the open
                x = go(s, False, True, sorted([r for r in spare if r[:2] != bad[:2]] + [bad],
                                              key=lambda r: r[:2]))
                rep.ok("an invalid volume in a usable second source stops the program",
                       isinstance(x, str), (seed, s, form, i))
        if s == "B0-paper" or s not in PAPER and s not in EXEC:
            continue            # B0 has no VWAP: 09:36 is no input. The rest have no recovery
        sound, price = go(s, False, True, spare), go(s, False, True, above)
        if isinstance(sound, str) or isinstance(price, str):
            rep.ok("a usable second source with an invalid price does not stop the program",
                   False, (seed, s, str(sound)[:60], str(price)[:60]))
            continue
        rep.ok("a usable second source with an invalid price does not stop the program", True)
        first = min(gone)                               # later days follow from this one
        day = lambda o: [x for x in o["sessions"] if x["date"] == first][0]
        n, g, p = day(none), day(sound), day(price)
        if gone[first] == "G-data":
            rep.ok("at G-data a usable source with an invalid price recovers nothing",
                   n["status"] == p["status"] == "unpriced" and g["status"] == "priced",
                   (seed, s, n["status"], g["status"], p["status"]))
        else:
            rep.ok("at G-notrade a usable source with an invalid price contradicts the class, "
                   "and an unusable one does not", n["status"] == g["status"] == "priced" and
                   p["status"] == "unpriced", (seed, s, n["status"], g["status"], p["status"]))


def input_errors(rep, seed):
    """IC-80 and IC-87: an input no rule covers stops the program. It gives no figures."""
    data = synthetic.dataset(7500 + seed, n=20, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    volume = [list(r) for r in data["primary"]]
    volume[700][6] = 0
    broken = {
        "two dividend records for one date": dict(data, dividends=[
            {"ex_date": cal[17], "amount": "0.50"}, {"ex_date": cal[17], "amount": "2.00"}]),
        "a volume of zero": dict(data, primary=volume)}
    for i, (what, v) in enumerate(NO_VOLUME):           # in the session, or before it opens
        rows = [list(r) for r in data["primary"]]
        n = 700 + 390 * i
        if (i + seed) % 2:
            rows[n][6] = v
        else:
            d = rows[n][0]
            n = min(k for k, r in enumerate(rows) if r[0] == d)
            rows.insert(n, [d, "08:00"] + rows[n][2:6] + [v])
        broken["a volume that is none", what] = dict(data, primary=rows)
    for s in IDS:
        for what, x in broken.items():
            try:
                out = RUN(x, spec_run(s, x))["status"]
            except Exception:
                out = "stopped"
            name, form = what if isinstance(what, tuple) else (what, "")
            rep.ok("an input error stops the program: " + name, out == "stopped",
                   (seed, s, form, out))
        r = spec_run(s, data)
        wrong = [("overrides", "setting_not_defined")]
        if s in EXEC:
            wrong += [("delays", "delay_condition"), ("margin", "margin_not_defined"),
                      ("cost", "cost_not_defined")]
        odd = [list(x) for x in data["primary"]]
        blank = [list(x) for x in odd]
        for i, p in zip(range(400, len(odd), 977), (".5", "1e2", "1/3", "+100", " 100") * 99):
            odd[i][2 + i % 4], blank[i][2 + i % 4] = p, "NaN"
        a, b = [RUN(dict(data, primary=x), r) for x in (odd, blank)]
        rep.ok("a price that is no decimal string is not a number", a == b, (seed, s))
        for field, why in wrong[2:]:                    # the scenario itself is no name
            for held in (["S1"], {"scenario": "S1"}, 1):
                o = RUN(data, dict(r, **{field: {"scenario": held}}))
                rep.ok("a scenario that is no name is refused with its reason",
                       o["status"] == "refused" and o["refusal"] == why, (seed, s, field, held))
        for held in ("Gross", ["1"], 1):                # no fixture can hold these
            for field, why in wrong:
                o = RUN(data, dict(r, **{field: held}))
                rep.ok("a field that should hold an object is refused with its reason",
                       o["status"] == "refused" and o["refusal"] == why, (seed, s, field, held))
            o = RUN(data, r, test_inputs=held)
            rep.ok("a field that should hold an object is refused with its reason",
                   o["status"] == "refused" and o["refusal"] == "test_input_not_defined",
                   (seed, s, "test_inputs", held))


# ---- assertions 1 to 21 on every output ------------------------------------------
def assertions(rep, seed):
    rnd = random.Random(seed)
    rare = seed >= 24
    data = (synthetic.boundary_dataset(8000 + seed) if seed >= 40 else
            synthetic.rare_dataset(8000 + seed, n=32) if rare else synthetic.dataset(
                8000 + seed, trouble=("none", "verified", "mixed")[seed % 3], n=26))
    for r, test in (runs.rare_run_list if rare else runs.run_list)(data, rnd):
        if r["overrides"] and rnd.random() < 0.5:
            continue
        o = RUN(data, r, test_inputs=test, **({"ledger": True} if WITH_LEDGER else {}))
        rep.seen["runs in the assertions part"] += 1
        if o["status"] == "refused":                    # a rare list asks for 60 s
            rep.ok("4 a delay of 60 s is refused", o["refusal"] == "delay_condition" and
                   sum(float(x) for x in r["delays"].values()) >= 60, r)
            continue
        if WITH_LEDGER:
            ledger_assertions(rep, data, r, o)
        output_assertions(rep, data, r, o)


def ledger_assertions(rep, data, r, o):
    paper_a = r["spec_id"] in PAPER and r["spec_id"][0] == "A"
    seq = [x["event_seq"] for x in o["ledger"]]
    rep.many("3 event_seq is strict", len(seq),
             [a for a, b in zip(seq, seq[1:]) if b <= a])
    # the paper sizes Strategy A from the 09:35 open: idealised by its own rule (SPEC 1.1)
    read = [x for x in o["ledger"] if x["row"] == "input" and not (
        paper_a and x["bar_start_ts"] == 575 * 60 and x["bar_date"] == x["session"])]
    rep.many("1 inputs are available at the decision", len(read), [
        (r["spec_id"], x) for x in read if x["bar_date"] > x["session"] or
        x["bar_date"] == x["session"] and x["data_available_ts"] > x["decision_ts"]])
    timed = r["spec_id"] in EXEC and r["entry_level"] != "E0"
    inputs = collections.defaultdict(list)
    for x in o["ledger"]:
        if x["row"] == "input":
            inputs[x["session"], x["decision_ts"]].append(x)
        elif x["row"] == "notice":
            rep.ok("6 a notice is used only once it has arrived",
                   x["used"] == (x["data_available_ts"] <= x["decision_ts"]), x)
        elif x["row"] == "order":
            rep.ok("10 a missing fill bar has a context and a source for its class",
                   (x["gap_class"] is None) == (x["gap_context"] is None) ==
                   (x["evidence"] is None), x)
            if x.get("stop_exit_delay") is not None:
                rep.ok("9 lambda_stop", x["exit_live_ts"] - x["entry_fill_ts"] ==
                       x["stop_exit_delay"] > 0, x)
            if timed and x["decision_ts"]:
                got = inputs[x["date"], exact(x["decision_ts"])]
                rep.ok("3 an order comes after the inputs it was decided on",
                       got and max(y["event_seq"] for y in got) < x["event_seq"], x)
                rep.ok("4 the latest bar read is the decision bar",
                       got and max(y["bar_end_ts"] for y in got if y["bar_date"] ==
                                   x["date"]) == exact(x["decision_bar_end_ts"]), x)
                rep.ok("2 total delay", x["total_delay"] == exact(x["order_live_ts"]) -
                       exact(x["decision_bar_end_ts"]) > 0, x)
    about = ("gap_class", "gap_context", "evidence")
    rows = [x for x in o["ledger"] if x["row"] in ("input", "gap")]
    rep.many("13 a row about a missing bar has its class, its context and the evidence",
             len(rows), [(r["spec_id"], x) for x in rows if (
                 any(x[k] is not None for k in about) if x.get("present") else
                 x["gap_class"] not in ("G-halt", "G-notrade", "G-data", "none") or
                 x["gap_context"] not in CONTEXTS or not x["evidence"])])
    if r["spec_id"] in PAPER + EXEC:
        met = {(x["session"], x["gap_context"]) for x in o["ledger"] if x["row"] == "gap"}
        for t in o["trades"]:
            f = set(t["flags"])
            carried = r["spec_id"][0] == "A" and f & {"carried_through_halt",
                                                      "carried_through_notrade"}
            rep.ok("13 a gap met by an open position is in the ledger",
                   (not carried or (t["date"], "open_position") in met) and
                   ("scheduled_exit_carried" not in f or
                    (t["date"], "scheduled_exit") in met), (r["spec_id"], t))
    if r["spec_id"][0] == "B" and "-code-" not in r["spec_id"]:
        pc = {x["session"]: x for x in o["ledger"] if x["row"] == "window" and x["what"] == "pc"}
        for s in o["sessions"]:
            if s["pc_status"] is None:
                continue
            x = pc.get(s["date"])
            good = x is not None and x["status"] == s["pc_status"] and x["price"] == s["PC_raw"]
            if good and x["sources"]:
                (day, at, source), = x["sources"]
                pool = data["primary"] if source == "primary" else data["second"]["rows"]
                good = any(y[0] == day and y[1] == at and float(y[5]) == x["price"]
                           for y in pool)
            rep.ok("15 the previous close names its bar", good and
                   (x["sources"] is None) == (s["PC_raw"] is None), (r["spec_id"], s, x))
    held = set(rows_of(data))
    second = data["second"] or {"rows": []}
    spare = {(x[0], t2m(x[1])) for x in second["rows"]}
    logged = {(x["date"], x["minute"]) for x in o["log"] if x["kind"] == "missing_bar"}
    for d, close in data["calendar"]:
        gone = {(d, m) for m in range(OPEN, t2m(close))} - held
        rep.ok("no silent fallback: every gap is logged", gone - spare <= logged and
               (second.get("convention_proof") and not second.get("adjusted") or
                gone <= logged), (r["spec_id"], d))


@functools.lru_cache(maxsize=400000)
def prices(*row):
    """The four prices of a delivered row as (all usable, close in range, open in range)."""
    if not all(isinstance(x, str) and NUMBER(x) for x in row):
        return False, False, False
    o, h, l, c = [Fraction(x) for x in row]
    good = min(o, h, l, c) > 0
    return good, good and l <= c <= h, good and l <= o <= h


def usable(sid, row):
    """IC-07 for one delivered row of a regular minute other than 09:30."""
    return prices(*row[2:6])[0 if sid[0] == "A" else 1]


def sound(row):
    """IC-92 for one row of the second source: finite prices above zero, and both its open
    and its close inside its own range."""
    return all(prices(*row[2:6]))


def day_view(data, sid, d):
    """(bars held after recovery, class of every missing regular minute), read from the
    input by the rules of IC-07, IC-19, IC-63, IC-64 and IC-92. No program is asked."""
    close = t2m(dict(map(tuple, data["calendar"]))[d])
    halts = [(exact(h["start"]), None if h["end"] is None else exact(h["end"]))
             for h in data["halts"] if h["date"] == d]
    over = lambda m: any(a <= m * 60 and (b is None or b >= (m + 1) * 60) for a, b in halts)
    second = data["second"]
    spare = {t2m(x[1]): x for x in second["rows"] if x[0] == d} if second and not \
        second["adjusted"] and second["convention_proof"] else {}
    given = {t2m(t): k for x, t, k in data["gaps"] if x == d}
    rows = {t2m(x[1]): x for x in data["primary"] if x[0] == d}
    held, gone = {}, {}
    for m in range(OPEN, close):
        row = rows.get(m)
        if row is not None and (m == OPEN or usable(sid, row)):
            held[m] = row
            continue
        if m in spare and not over(m) and sound(spare[m]):
            held[m] = spare[m]
            continue
        k = "G-data" if row is not None else given.get(m)
        if k == "G-notrade" and m in spare and not over(m):
            k = "G-data"                                # an unsound bar is still evidence
        gone[m] = "G-data" if k == "G-halt" and not over(m) else k
    return held, gone


def same_bar_case(r, data, t, a, b, o):
    """The case of VAL 3, assertion 7, that lets this exit through, or None. Every condition
    of the row is tested. The three cases are provisional: nobody has approved them."""
    sid, d = r["spec_id"], t["date"]
    if a != b or (sid not in PAPER and sid not in EXEC):
        return None
    held, gone = day_view(data, sid, d)
    last = t2m(dict(map(tuple, data["calendar"]))[d]) - 1
    if a not in held or abs(float(held[a][5]) - t["exit_ref"]) > 1e-9:
        return None                                     # all three take the bar's close
    flag = "scheduled_exit_carried" in t["flags"]
    if sid[0] == "A" and passed_over(sid, t, held, a, b):
        return None                                     # the stop or the target comes first
    if t["exit_type"] == "scheduled" and a < last:
        after = [gone.get(m) for m in range(a + 1, last + 1)]
        return "7a" if after[-1] == "G-notrade" and set(after) <= set(VERIFIED) and flag \
            and t["exit_class"] == "conditional_bar_scenario" else None
    ov = r["overrides"]
    extended = t["entry_class"] == "next_bar_open_proxy" and (
        ov.get("lifetime_rule") in ("SG-reopen", "SG-nextbar") or
        ov.get("notrade_record") == "nextbar_fill")
    if sid in EXEC:                                     # the order row must say so too
        extended = extended and any(
            q["date"] == d and q["kind"] == "open" and q["fill_ts"] and
            int(sec(q["fill_ts"])) == a * 60 > sec(q["fill_ref_bar_start_ts"])
            for q in o["orders"])
    if not extended or flag:
        return None
    if t["exit_type"] == "scheduled":
        return "7b" if t["exit_class"] == (
            "scheduled_close" if sid in EXEC else IDEAL if sid[0] == "A" else SAME) else None
    if t["exit_type"] == "signal" and sid in PAPER and sid[0] == "B" and \
            t["exit_class"] == SAME:
        return "7c" if any(
            x["date"] == d and t2m(x["tau"]) == a + 1 and
            x["action"] in ("close", "reverse_to_long", "reverse_to_short")
            for x in o["decisions"]) else None
    return None


CASES = {"7a": "7a, carried scheduled exit", "7b": "7b, scheduled exit after an extended fill",
         "7c": "7c, signal exit after an extended fill"}


def touched(sid, t, row):
    """Does the bar's range reach the stop, and the target by the file's test?"""
    h, l, side = float(row[3]), float(row[4]), t["side"]
    near, far = (l, h) if side == 1 else (h, l)
    beyond = side * (far - t["target"]) if t["target"] is not None else -1
    test = SPEC[sid]["fixed"]["target_test"]
    return side * (near - t["stop"]) <= 1e-9, (
        beyond >= -1e-9 if test == "touch" else beyond >= 0.01 - 1e-9
        if test == "through by one tick" else beyond > 1e-9)


def passed_over(sid, t, held, a, b):
    """Strategy A, paper and -exec: True when the exit of the record ignores something that
    came first. A fill at or beyond the stop leaves in a later bar and in no other way. A
    level that a bar reached takes the trade out there, the stop before the target. The
    bars are read again here, from the input."""
    if t["side"] * (t["entry_ref"] - t["stop"]) <= 1e-9:
        return t["exit_type"] != "through_stop" or b <= a
    for m in range(a, b + 1):
        if m in held:
            stop, target = touched(sid, t, held[m])
            if m < b or t["exit_type"] == "scheduled":
                if stop or target:
                    return True
            elif t["exit_type"] == "target" and stop:
                return True
    return t["exit_type"] == "through_stop"


def resting_price(sid, t, row):
    """SPEC 1.1 and 5.2: the exit reference of a stop or a target in the bar `row`."""
    o, side = float(row[2]), t["side"]
    if t["exit_type"] == "stop":
        gap = side * (o - t["stop"]) < -1e-9
        return (o, "gap_open") if gap else (t["stop"], "resting_level")
    gap = sid in PAPER and side * (o - t["target"]) > 1e-9
    return (o if gap else t["target"]), None


def level_reached(sid, t, rows):
    """A stop or a target can take a trade out only if the entry was inside the level and
    the bar's range reached it, by the target test of the file (F-A4, F-A6). `rows` are the
    delivered rows of the exit's minute, the primary source first."""
    nb, side, kind = "-nb" in sid, t["side"], t["exit_type"]
    row = next((x for x in rows if nb or usable(sid, x)), None)
    if row is None or t[kind] is None:
        return False
    slack = 0 if nb else 1e-9                           # a notebook's level is its double
    h, l = float(row[3]), float(row[4])
    if kind == "stop":
        near = l if side == 1 else h
        return side * (t["entry_ref"] - t["stop"]) > 0 and side * (near - t["stop"]) <= slack
    beyond = side * ((h if side == 1 else l) - t["target"])
    test = SPEC[sid]["fixed"]["target_test"]
    return side * (t["target"] - t["entry_ref"]) > 0 and (
        beyond >= -slack if test == "touch" else beyond >= 0.01 - slack
        if test == "through by one tick" else beyond > slack)


def exit_after_entry(rep, r, data, t, a, b, o, reached):
    """Assertion 7. A stop or a target may leave in the entry's bar at its own level only,
    and only if the entry was inside that level and the bar reached it."""
    if b > a:
        return True
    if b == a and t["exit_type"] == "stop":
        return reached and t["stop_exit_ref"] == "resting_level" and \
            t["exit_ref"] == t["stop"]
    if b == a and t["exit_type"] == "target":
        return reached and t["exit_ref"] == t["target"]
    if "-nb" in r["spec_id"]:                           # as coded: a day of exactly six rows
        n = sum(x[0] == t["date"] and x[1] <= "15:59" for x in data["primary"])
        if b == a and t["exit_type"] == "scheduled" and n == 6:
            rep.seen["notebook as coded: in and out in the sixth and last row"] += 1
            return True
        return False
    case = same_bar_case(r, data, t, a, b, o)
    if case:
        rep.seen["let through provisionally: " + CASES[case]] += 1
        rep.seen["of those, one print is both the entry and the exit"] += (
            t["entry_class"] == SAME)
    return case is not None


def output_assertions(rep, data, r, o):
    sid, level = r["spec_id"], r["entry_level"]
    paper, ex, code = sid in PAPER, sid in EXEC, "-code-" in sid
    trades = collections.defaultdict(list)
    for t in o["trades"]:
        trades[t["date"]].append(t)
    w = lambda *x: (sid, r["overrides"], level) + x
    supplied = ("conditional_bar_scenario", "next_bar_open_proxy")
    bars = collections.defaultdict(list)
    spare = data["second"]                              # IC-63: an unusable one is not read
    spare = spare["rows"] if spare and not spare["adjusted"] and spare["convention_proof"] else []
    for x in data["primary"] + spare:
        bars[x[0], t2m(x[1])].append(x)
    by_day, views = collections.defaultdict(lambda: ([], [])), {}
    if sid[0] == "A" and (paper or ex):
        for i, rows in enumerate((data["primary"], spare)):
            for x in rows:
                by_day[x[0]][i].append(x)

    def held(d):
        """The bars of the day after recovery, read from the input."""
        if d not in views:
            p, s = by_day[d]
            views[d] = day_view(dict(data, primary=p, second=data["second"] and dict(
                data["second"], rows=s)), sid, d)[0]
        return views[d]

    def price(d, bar, field, p):
        return any(abs(float(x[field]) - p) < 1e-9 for x in bars[d, bar])

    feed = float(r["delays"]["feed"]) if ex and level != "E0" else 0
    for q in o["orders"]:
        ref = sec(q["fill_ref_bar_start_ts"])
        if q["fill_ts"]:
            rep.ok("4 the reference price is the open of the bar named", price(
                q["date"], int(sec(q["fill_ts"])) // 60, 2, q["ref_price"]), w(q))
        if q["kind"] == "open" and q["decision_ts"]:
            at = sec(q["decision_ts"])
            rep.ok("6 no order into a halt that is known", not any(
                h["date"] == q["date"] and sec(h["start"]) + feed <= at and
                (h["end"] is None or at < sec(h["end"])) for h in data["halts"]), w(q))
            if sid[0] == "A" and q["side"] == -1:
                rep.ok("6 no short order under a restriction that is known", not any(
                    x["date"] == q["date"] and (x.get("carried") or sec(x["time"]) + feed
                                                <= at) for x in data["ssr"]), w(q))
        if q["decision_ts"]:
            ts = [sec(q[k]) for k in ("decision_bar_end_ts", "data_available_ts",
                                      "decision_ts", "order_submit_ts", "order_live_ts")]
            if level != "E0":
                rep.ok("2 order of timestamps", ts == sorted(ts) and ts[4] > ts[0] and
                       ts[4] < ref == ts[0] + 60, w(q))
            else:                                       # no delay: the next print
                rep.ok("2 at E0 the price minute starts where the decision bar ends",
                       ref == ts[0] == ts[4] and ts == sorted(ts), w(q))
        fill = sec(q["fill_ts"])
        rep.ok("2 fill not before its reference", fill is None or fill >= ref, w(q))
        if level != "E0" and q["kind"] == "open" and fill is not None:
            rep.ok("11 entry class", q["fill_class"] == "next_bar_open_proxy", w(q))
        if q["kind"] == "open":
            rep.ok("10 lifetime rule and expiry", q["lifetime_rule"] and
                   q["entry_expiry_ts"] and (fill is None or fill < sec(q["entry_expiry_ts"]))
                   and (q["lifetime_rule"] != "F-AX3" or fill is None or fill < ref + 60), w(q))
        rep.ok("10 no price from a data gap", q["gap_class"] not in ("G-data", "none")
               or fill is None, w(q))
        rep.ok("10 a missing fill bar has a class", (q["gap_class"] is None) == (
            fill == ref), w(q))
    acts = {"open": ("open_long", "open_short", "reverse_to_long", "reverse_to_short"),
            "close": ("close", "reverse_to_long", "reverse_to_short")}
    decided = {(x["date"], t2m(x["tau"])): x for x in o.get("decisions") or ()}
    sent = {(q["date"], q["kind"], q["fill_ts"] and int(sec(q["fill_ts"])) // 60,
             q["ref_price"]) for q in o["orders"]}

    def backed(t, leg, kind):
        """The leg belongs to an order that filled there, or in a Strategy B paper file to
        a decision taken at the end of its bar, at that decision's price."""
        bar, p = t2m(t[leg + "_bar"]), t[leg + "_ref"]
        if ex:
            return (t["date"], kind, bar, p) in sent
        x = decided.get((t["date"], bar + 1))
        return x is not None and x["action"] in acts[kind] and x["p"] == p
    for t in o["trades"]:
        if ex or paper and sid[0] == "B" and t["entry_class"] == SAME:
            rep.ok("2 every entry has its order, or its decision in a paper file",
                   backed(t, "entry", "open"), w(t))
        ordered = ex and t["exit_type"] in ("signal", "through_stop")
        if t["exit_bar"] and (ordered or paper and t["exit_type"] == "signal" and
                              t["exit_class"] == SAME):
            rep.ok("2 every signal exit has its order, or its decision in a paper file",
                   backed(t, "exit", "close"), w(t))
        rep.ok("4 the entry price is a price of the bar named", price(
            t["date"], t2m(t["entry_bar"]), 5 if t["entry_class"] == SAME else 2,
            t["entry_ref"]), w(t))
        if paper or level == "E0":
            rep.ok("5 idealised entry", t["entry_class"].startswith("idealised:") or
                   t["entry_class"] in supplied, w(t))
        if t["exit_bar"]:
            a, b = t2m(t["entry_bar"]), t2m(t["exit_bar"])
            resting = t["exit_type"] in ("stop", "target")
            reached = resting and level_reached(sid, t, bars[t["date"], b])
            rep.ok("7 exit after entry, or one of the cases 7a to 7c",
                   exit_after_entry(rep, r, data, t, a, b, o, reached), w(t))
            if resting:
                rep.ok("7 a resting exit: entry inside the level, and a bar that reached it",
                       reached, w(t))
            if sid[0] == "A" and (paper or ex):
                rep.ok("7 no stop, target or fill beyond the stop is passed over",
                       not passed_over(sid, t, held(t["date"]), a, b), w(t))
                if resting:
                    p, ref = resting_price(sid, t, held(t["date"])[b])
                    rep.ok("4 the price of a stop or a target: its level, or the open beyond it",
                           abs(p - t["exit_ref"]) < 1e-9 and t["stop_exit_ref"] == ref, w(t))
            if t["exit_type"] in ("scheduled", "signal", "through_stop"):
                close = t["exit_type"] == "scheduled" or t["exit_class"] == SAME
                rep.ok("4 the exit price is a price of the bar named", price(
                    t["date"], b, 5 if close else 2, t["exit_ref"]), w(t))
        if t["exit_type"] == "through_stop":
            rep.ok("9 class of a through-stop exit",
                   t["exit_class"] == "conditional_bar_scenario", w(t))
            fill = next(x for x in bars[t["date"], t2m(t["entry_bar"])] if usable(sid, x))
            rep.ok("9 SX-adv is the worse of the fill bar's extreme and the exit of record",
                   abs(t["adv_exit_ref"] - (min(float(fill[4]), t["exit_ref"])
                                            if t["side"] == 1 else
                                            max(float(fill[3]), t["exit_ref"]))) < 1e-9, w(t))
            rep.seen["the adverse scenario is the entry's own print (IC-93, provisional)"] += (
                t["adv_exit_ref"] == t["entry_ref"])
        else:
            rep.ok("9 no adverse scenario on another exit", t["adv_exit_ref"] is None and
                   t["adv_exit_price"] is None and t["adv_net"] is None, w(t))
    if code:
        for i, s in enumerate(o["sessions"]):
            rep.ok("18, 21 literal_row and input status", s["literal_row"] in (
                "not_in_loop", "skipped", "processed", "absent") and (
                s["literal_input_status"] is None) == (s["literal_row"] == "not_in_loop"),
                w(s))
        have = [s for s in o["sessions"] if s["literal_row"] != "absent"]
        off_calendar = {x[0] for x in data["primary"]} - {d for d, _ in data["calendar"]}
        for p, s in zip(have, have[1:]):
            if any(p["date"] < x < s["date"] for x in off_calendar):
                continue                                # IC-70: a day with no record
            if s["literal_row"] == "processed":
                rep.ok("21 literal equity", abs(s["aum_read"] - p["aum"]) < 1e-6 and
                       abs(s["aum"] - s["aum_read"] - s["net"]) < 1e-6 and
                       s["literal_aum_source"] == ("written" if p["literal_row"] ==
                                                   "processed" else "unwritten"), w(s))
            else:
                rep.ok("21 a skipped row keeps the starting capital",
                       s["aum"] == float((o["test_inputs"] or {}).get("A_0", 100000)) and
                       s["ret"] is None, w(s))
        return
    if not (paper or ex):
        return
    status = [s["equity_status"] for s in o["sessions"]]
    fre = r["overrides"].get("equity_rule") == "fre"
    rep.ok("20 unknown equity stays unknown", status == sorted(status) and
           not (fre and "unknown" in status), w(status))
    A = None
    for s in o["sessions"]:
        ts = trades[s["date"]]
        z = w(s)
        rep.ok("12 no unpriced session has a figure", s["status"] != "unpriced" or
               s["net"] is None and s["ret"] is None and s["flags"], z)
        if s["status"] == "priced" and not ts:
            rep.ok("14 zero only by rule or verified fact", s["net"] == 0 and
                   "data_quality_unresolved" not in s["flags"], z)
        if s["equity_status"] == "unknown":
            rep.ok("19 nothing sized while equity is unknown", s["A"] is None and
                   all(t["shares"] is None and t["net"] is None for t in ts) and
                   (s["status"] == "priced") == (not ts and not s["unpriced_context"]) or
                   s["status"] == "warmup", z)
        elif A is not None and not fre:
            rep.ok("19 A is the equity after the session before", abs(s["A"] - A) < 1e-6, z)
        A = None if s["net"] is None and s["status"] != "warmup" or \
            s["equity_status"] == "unknown" else s["A"] + (s["net"] or 0)
        if sid[0] == "A" and s["R_plan"] is not None and s["R_plan"] <= 0:
            rep.ok("8 no order without risk", not ts and
                   "no_order_zero_risk" in s["flags"], z)
        if sid[0] == "B" and s["status"] != "warmup":
            rep.ok("15 pc_status", s["pc_status"] in (
                "last_bar", "carried", "recovered", "undefined") and
                (s["PC"] is None) == (s["pc_status"] == "undefined"), z)
            no_amount = sid.endswith(".code") and any(      # IC-60: the raw close is known
                x["ex_date"] == s["date"] and x["amount"] is None
                for x in data["dividends"])
            rep.ok("15 PC_raw", s["pc_status"] == "undefined" if s["PC_raw"] is None
                   else s["pc_status"] != "undefined" or no_amount, z)
        if sid.startswith("B2"):
            rep.ok("17 vol_window_status", s["vol_window_status"] in (
                "complete", "undefined_market_fact", "insufficient_history",
                "unresolved") and (s["sigma_d"] is None) ==
                (s["vol_window_status"] != "complete"), z)
            if s["vol_window_status"] == "unresolved":
                rep.ok("17 unknown volatility sizes nothing",
                       all(t["shares"] is None for t in ts), z)
    if sid[0] == "B":
        idx = {d: i for i, (d, _) in enumerate(data["calendar"])}
        done = {s["date"]: s for s in o["sessions"]}
        for x in o["decisions"]:
            st = x["band_window_status"]
            rep.ok("16 band status and sources", st in (
                "complete", "substituted", "undefined_market_fact", "unresolved") and
                (x["window_dates"] is not None) == (st in ("complete", "substituted")), w(x))
            if st == "unresolved":
                rep.ok("16 an unresolved band gives no return", x["action"] == "unresolved"
                       and done[x["date"]]["status"] == "unpriced", w(x))
            if x["window_dates"]:
                n = [idx[d] for d in x["window_dates"]] + [idx[d] for d, _ in x["passed_over"]]
                rep.ok("16 the window is the sessions before t, none left out",
                       sorted(n) == list(range(min(n), idx[x["date"]])) and
                       len(x["window_dates"]) == 14, w(x))
            if st == "undefined_market_fact":
                # IC-15: an unknown price or VWAP is tested before the band
                unknown = x["action"] == "unresolved" and set(
                    done[x["date"]]["unpriced_context"]) & {"decision_bar", "vwap_input"}
                rep.ok("16 no band, no opening", unknown or
                       x["action"] in ("none", "close", "working")
                       and (x["action"] != "close" or "closed_band_undefined" in x["flags"]),
                       w(x))
    c = o["cell"]
    n = sum(s["status"] == "unpriced" for s in o["sessions"])
    rep.ok("12 completeness class", c["n_unpriced"] == n and
           (c["class"] == "incomplete") == (n > 0) and (c["headline"] is None) ==
           (n > 0 or not c["n_sessions"]) and (c["class"] is None) == (not c["n_sessions"]),
           w(c))                                        # IC-67: no session, no class
    count = collections.Counter(f for s in o["sessions"] if s["status"] != "warmup"
                                for f in s["flags"])
    rep.ok("12 sessions counted under each flag", c["flag_sessions"] == dict(count), w(c))
    if any(g in s["flags"] for s in o["sessions"] for g in ["data_quality_unresolved"]):
        rep.ok("13 a data gap leaves the session unpriced", all(
            s["status"] == "unpriced" for s in o["sessions"]
            if "data_quality_unresolved" in s["flags"]), w())


PLAN = [(future_perturbation, 80), (truncation, 18), (bar_perturbation, 14),
        (delay_boundary, 1), (gap_classes, 14), (same_bar_cases, 8),
        (extended_cases, 12), (exception_is_narrow, 24), (windows, 10), (equity_state, 10),
        (adjusted_source, 6), (second_source, 6), (input_errors, 2), (assertions, 52)]
NOT_RUN = {
    "bar-stamp convention": "it tests a vendor's file; no vendor data is authorised",
    "daylight-saving changes": "the synthetic input is in exchange time; there is no "
                               "conversion to test",
    "assertion 21, other-output clause": "withheld until F-B12 is confirmed",
    "assertions on quote_based fills": "EQ is not built (H-04)",
    "ledger assertions on the second implementation": "only the engine writes the event "
                                                      "ledger"}


def job(a):
    global RUN, WITH_LEDGER
    name, seed, impl, path = a
    if path and path not in sys.path:
        sys.path.insert(0, path)
    RUN = importlib.import_module(impl).run
    WITH_LEDGER = "ledger" in inspect.signature(RUN).parameters
    rep, t = Report(), time.time()
    try:
        globals()[name](rep, seed)
    except Exception as e:
        import traceback
        rep.bad.append((name, "%s: %s %s" % (type(e).__name__, e,
                                             traceback.format_exc()[-400:])))
    return name, rep.checks, rep.bad, rep.seen, time.time() - t


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--impl", default="engine")
    a.add_argument("--path")
    a.add_argument("--out")
    a.add_argument("--only")
    a.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 5))
    a.add_argument("--scale", type=float, default=1.0,
                   help="share of the seeds; below 1 is for mutation checks only")
    a.add_argument("--show", type=int, default=15)
    a.add_argument("--until-fail", action="store_true",
                   help="stop at the first failed check: for planted faults, never for a pass")
    a = a.parse_args()
    # a share of the seeds is spread over the whole list, so that it holds rare sets too
    share = lambda n: sorted({k * n // max(1, int(n * a.scale))
                              for k in range(max(1, int(n * a.scale)))})
    jobs = [(f.__name__, i, a.impl, a.path) for f, n in PLAN for i in share(n)
            if not a.only or a.only in f.__name__]
    if a.until_fail:                                    # one seed of every part comes first
        rank = collections.Counter()
        jobs = sorted(jobs, key=lambda j: (rank.update([j[0]]), rank[j[0]])[1])
    res = []
    with mp.Pool(a.workers) as pool:
        for r in pool.imap_unordered(job, jobs, chunksize=1):
            res.append(r)
            if a.until_fail and any(n in r[1] for n, _ in r[2]):
                break                                   # leaving the block ends the pool
    checks, bad, spent = collections.Counter(), [], collections.Counter()
    seen = collections.Counter()
    for name, c, b, x, t in res:
        checks += c
        seen += x
        bad += b
        spent[name] += t
    failed = collections.Counter(n for n, _ in bad)
    for n in sorted(checks, key=lambda x: (int((re.match(r"\d+", x) or [0])[0]), x)):
        print("%-62s %8d checks  %s" % (n, checks[n], "FAIL %d" % failed[n]
                                        if failed[n] else "pass"))
    for n in failed:
        if n not in checks:
            print("%-62s ERROR" % n)
    for n, d in bad[:a.show]:
        print("  FAILED %s: %s" % (n, d))
    for n in sorted(seen):
        print("%-62s %8d" % (n, seen[n]))
    for n, why in NOT_RUN.items():
        print("%-62s not run: %s" % (n, why))
    print("%s: %d checks, %d failed" % (a.impl, sum(checks.values()), len(bad)))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump({"label": "prototype, provisional configuration",
                       "implementation": a.impl, "checks": dict(checks),
                       "failed": dict(failed), "counts": dict(seen), "not_run": NOT_RUN,
                       "specifications": compare.spec_version(),
                       "program_sha256": compare.program_hash(a.impl),
                       "levels_and_settings": "every file at its default settings; each "
                       "defined alternative alone; random combinations on the rare sets"},
                      f, indent=1)
            f.write("\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
