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
import importlib
import inspect
import json
import multiprocessing as mp
import os
import random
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
SAME = "idealised:same_print_as_decision"
RUN = None
WITH_LEDGER = False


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


def nothing_after_entry(rep, seed):
    """Bars missing from the minute after the entry to the close, class G-notrade: the
    conflict IC-83. The exit is carried to the entry's own bar, and must say so."""
    rnd = random.Random(seed)
    data = synthetic.dataset(4500 + seed, n=20, trouble="none")
    cal = [d for d, _ in data["calendar"]]
    ends = {d: t2m(c) for d, c in data["calendar"]}
    for s in EXEC + PAPER:
        i0 = 16 if s[0] == "B" else 0
        base = RUN(data, spec_run(s, data, first=i0))
        if not base["trades"]:
            continue
        t = rnd.choice(base["trades"])
        d, m = t["date"], t2m(t["entry_bar"])
        gone = [(d, x) for x in range(m + 1, ends[d])]
        p = with_rows(data, {k: None for k in gone})
        p["gaps"] = data["gaps"] + [[d, m2t(x), "G-notrade"] for _, x in gone]
        r = dict(spec_run(s, p, first=cal.index(d)), last=d)
        o = RUN(p, r)
        last = [x for x in o["trades"] if x["entry_bar"] == t["entry_bar"]]
        # Strategy B can order an exit at a later decision; it then finds no price at all
        ordered = any(x["action"] in ("close", "reverse_to_long", "reverse_to_short") and
                      t2m(x["tau"]) > m for x in o["decisions"])
        rep.ok("an exit in the entry's bar is flagged as carried", len(last) == 1 and (
            last[0]["exit_type"] in ("stop", "target") or
            (last[0]["exit_bar"] is None and session(o, d)["status"] == "unpriced"
             if ordered else last[0]["exit_bar"] == t["entry_bar"] and
             "scheduled_exit_carried" in last[0]["flags"])), (seed, s, d, last))
        output_assertions(rep, p, r, o)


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
        o = [RUN(p, spec_run(s, p, first=first, overrides={"A_0": a}))
             for a in ("100000", "250000")]
        full = [RUN(data, spec_run(s, data, first=first, overrides={"A_0": a}))
                for a in ("100000", "250000")]
        pick = lambda y, k, late: [x for x in y[k] if (x["date"] > cal[g]) == late]
        for k in ("sessions", "trades", "orders", "decisions"):
            rep.equal("equity state: nothing later depends on A_0", pick(o[0], k, True),
                      pick(o[1], k, True), (seed, s, k))
        early = [pick(y, "trades", False) for y in o]
        rep.equal("equity state: A_0 changes no price before the gap",
                  *[[{k: v for k, v in t.items() if k not in (
                      "shares", "net", "R_budget", "adv_net")} for t in y] for y in early],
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


# ---- assertions 1 to 21 on every output ------------------------------------------
def assertions(rep, seed):
    rnd = random.Random(seed)
    rare = seed >= 24
    data = synthetic.rare_dataset(8000 + seed, n=32) if rare else synthetic.dataset(
        8000 + seed, trouble=("none", "verified", "mixed")[seed % 3], n=26)
    for r in (runs.rare_run_list if rare else runs.run_list)(data, rnd):
        if r["overrides"] and rnd.random() < 0.5:
            continue
        o = RUN(data, r, ledger=True) if WITH_LEDGER else RUN(data, r)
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
    held = set(rows_of(data))
    second = data["second"] or {"rows": []}
    spare = {(x[0], t2m(x[1])) for x in second["rows"]}
    logged = {(x["date"], x["minute"]) for x in o["log"] if x["kind"] == "missing_bar"}
    for d, close in data["calendar"]:
        gone = {(d, m) for m in range(OPEN, t2m(close))} - held
        rep.ok("no silent fallback: every gap is logged", gone - spare <= logged and
               (second.get("convention_proof") and not second.get("adjusted") or
                gone <= logged), (r["spec_id"], d))


def same_bar_exit(rep, data, t, a, b):
    """IC-83 only: a scheduled exit carried back to the entry's bar over minutes in which
    nothing traded. Counted, so that the report shows how often it was let through."""
    last = t2m(dict(map(tuple, data["calendar"]))[t["date"]]) - 1
    held = {m for d, m in rows_of(data) if d == t["date"]}
    if b == a == last and t["exit_type"] == "scheduled":
        rep.seen["let through: entry at the open of the last bar, exit at its close"] += 1
        return True
    if b == a and t["exit_type"] == "scheduled" and "scheduled_exit_carried" in t["flags"] \
            and not held & set(range(a + 1, last + 1)):
        rep.seen["let through: carried exit in the entry bar (IC-83)"] += 1
        return True
    return False


def output_assertions(rep, data, r, o):
    sid, level = r["spec_id"], r["entry_level"]
    paper, ex, code = sid in PAPER, sid in EXEC, "-code-" in sid
    trades = collections.defaultdict(list)
    for t in o["trades"]:
        trades[t["date"]].append(t)
    w = lambda *x: (sid, r["overrides"], level) + x
    supplied = ("conditional_bar_scenario", "next_bar_open_proxy")
    bars = collections.defaultdict(list)
    for x in data["primary"] + (data["second"] or {"rows": []})["rows"]:
        bars[x[0], t2m(x[1])].append(x)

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
    for t in o["trades"]:
        rep.ok("4 the entry price is a price of the bar named", price(
            t["date"], t2m(t["entry_bar"]), 5 if t["entry_class"] == SAME else 2,
            t["entry_ref"]), w(t))
        if paper or level == "E0":
            rep.ok("5 idealised entry", t["entry_class"].startswith("idealised:") or
                   t["entry_class"] in supplied, w(t))
        if t["exit_bar"]:
            a, b = t2m(t["entry_bar"]), t2m(t["exit_bar"])
            rep.ok("7 exit after entry", b > a or t["exit_type"] in ("stop", "target")
                   and b == a or same_bar_exit(rep, data, t, a, b), w(t))
            if t["exit_type"] in ("scheduled", "signal", "through_stop"):
                close = t["exit_type"] == "scheduled" or t["exit_class"] == SAME
                rep.ok("4 the exit price is a price of the bar named", price(
                    t["date"], b, 5 if close else 2, t["exit_ref"]), w(t))
        if t["exit_type"] == "through_stop":
            rep.ok("9 class of a through-stop exit",
                   t["exit_class"] == "conditional_bar_scenario", w(t))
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
                       s["aum"] == 100000 and s["ret"] is None, w(s))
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
           (c["class"] == "incomplete") == (n > 0) and (c["headline"] is None) == (n > 0),
           w(c))
    if any(g in s["flags"] for s in o["sessions"] for g in ["data_quality_unresolved"]):
        rep.ok("13 a data gap leaves the session unpriced", all(
            s["status"] == "unpriced" for s in o["sessions"]
            if "data_quality_unresolved" in s["flags"]), w())


PLAN = [(future_perturbation, 80), (truncation, 18), (bar_perturbation, 14),
        (delay_boundary, 1), (gap_classes, 14), (nothing_after_entry, 6), (windows, 10), (equity_state, 10),
        (adjusted_source, 6), (assertions, 40)]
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
    a = a.parse_args()
    # a share of the seeds is spread over the whole list, so that it holds rare sets too
    share = lambda n: sorted({k * n // max(1, int(n * a.scale))
                              for k in range(max(1, int(n * a.scale)))})
    jobs = [(f.__name__, i, a.impl, a.path) for f, n in PLAN for i in share(n)
            if not a.only or a.only in f.__name__]
    with mp.Pool(a.workers) as pool:
        res = pool.map(job, jobs, chunksize=1)
    checks, bad, spent = collections.Counter(), [], collections.Counter()
    seen = collections.Counter()
    for name, c, b, x, t in res:
        checks += c
        seen += x
        bad += b
        spent[name] += t
    failed = collections.Counter(n for n, _ in bad)
    for n in sorted(checks, key=lambda x: (x[0].isdigit() and int(x.split()[0].strip(",")), x)):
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
