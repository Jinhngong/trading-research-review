#!/usr/bin/env python3
"""Supplementary fixtures S-1 to S-21: hand-built bars, hand-worked expected outputs.

Prototype, provisional configuration. Synthetic data only.

    python3 fixtures/build_S.py         writes fixtures/S/S-1.json ... S-21.json

There is no strategy in this file. Every outcome (which bar ends a trade, which order is
sent, which flag is set, which cost a leg pays) is written below as a literal, read from
the specification text. So is every entry price, exit price, result per share, net
result, share count and cell figure. The helpers recompute those literals with plain
arithmetic and stop at the first one that does not agree.

The history days, the band and VWAP arithmetic and the form of a Strategy B record come
from build_B1.py, by the same author. Importing it writes nothing.
"""
import json
import math
import os
import sys
from decimal import Decimal
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_B1 as b1                                                   # noqa: E402
from build_B1 import (CAL, CALM, CBS, CODE, D, EXEC, IDP, IDZ, NBO, PAPER, S64,  # noqa: E402
                      SCH, STD, T, UNRES, WIN, X1, X2, acted, bar, clean, counts, cses, day,
                      dc, dec_, ff, is_floor, r_paper, ses, signals, tp3, vw, with_close)

A_PAPER = ["A1-paper.touch", "A1-paper.through", "A2-paper.touch", "A2-paper.through"]
NB = ["A-nb2025", "A-nb2026"]
A_EXEC = ["A1-exec", "A2-exec"]
ALL_A = A_PAPER + NB + A_EXEC
ALL_B = PAPER + EXEC + CODE
RL = "resting_order_level"
DQ, XU = "data_quality_unresolved", "execution_unobservable"
APX, CAR, SC = "scheduled_exit_approx", "decision_price_carried", "scheduled_exit_carried"
NOH, EXP = "no_order_halt", "entry_expired_no_print"
LAB_IN = "literal, inputs unresolved"
LAB_EQ = "literal, equity from an unresolved session"
LIU = ["literal_input_unresolved"]

# four costs: s_in, s_out, s_stop, c
S1 = ("0.01", "0.01", "0.01", "0.0035")
FOUR = ("0.03", "0.005", "0.05", "0.001")
RUN_FOUR = {"cost": None, "test": {"cost": dict(zip(("s_in", "s_out", "s_stop", "c"), FOUR))}}


# ---------------------------------------------------------------- the literals, checked

def near(a, b):
    return abs(float(a) - float(b)) <= 1e-9 * max(1.0, abs(float(b)))


def say(t, ep, xp, rps, net):
    """The stated entry price, exit price, result per share and net result of a trade."""
    exact = isinstance(t["result_per_share"], F)
    for k, v in (("entry_price", ep), ("exit_price", xp), ("result_per_share", rps),
                 ("net", net)):
        if v is None:
            assert t[k] is None, (k, t[k])
        elif exact:
            assert t[k] == F(v), (k, v, float(t[k]))
        else:
            assert near(t[k], v), (k, v, t[k])
    t["_why"] = "%s: in %s, out %s, %s a share%s" % (
        "long" if t["side"] == 1 else "short", ep, xp, rps,
        "" if net is None else ", x %d = %s" % (t["shares"], net))
    return t


# ---------------------------------------------------------------- Strategy A

CA = ff.calendar("2099-01-05", 6)
A1, A2, A3, A4, A5, A6 = [c[0] for c in CA]
FLAT = {"flat": {"segments": [["09:30", "15:59", "100.00", 1000]]}}


def rng(o, h, l, c):
    """The five opening bars: open o, highest h, lowest l, last close c."""
    hi, lo = (o, c) if F(o) > F(c) else (c, o)
    return {"09:30": [o, o, o, o, 1000], "09:31": [o, o, l, o, 1000],
            "09:32": [o, h, o, o, 1000], "09:33": [o, o, o, o, 1000],
            "09:34": [o, hi, lo, c, 1000]}


def aday(five, segs, bars=None, omit=()):
    """A segment is (from, to, price) and a bar (o, h, l, c), at volume 1000 unless one is added."""
    out = {"segments": [[*(tuple(x) + (1000,))[:4]] for x in segs], "bars": dict(five)}
    for k, v in (bars or {}).items():
        out["bars"][k] = [*(tuple(v) + (1000,))[:5]]
    if omit:
        out["omit"] = list(omit)
    return out


AL = rng("100.00", "100.80", "99.00", "100.25")      # up candle: long, stop 99.00
AS = rng("100.00", "101.00", "99.20", "99.75")       # down candle: short, stop 101.00


def _at(date, side, sh, stop, eb, er, xb, xr, xt, sxr, cost, ec, xc, flags, A, priced):
    s_in, slip, c = cost
    er, xr, stop = F(er), F(xr), F(stop)
    ep, xp = er + side * F(s_in), xr - side * F(slip)
    rps = side * (xp - ep) - 2 * F(c)
    real = side * (er - stop)
    net = sh * rps if priced and sh is not None else None
    return {"date": date, "side": side, "shares": sh, "entry_bar": eb, "entry_ref": er,
            "entry_price": ep, "entry_class": ec, "stop": stop,
            "target": er + 10 * side * real if real > 0 else None,
            "exit_bar": xb, "exit_ref": xr, "exit_price": xp, "exit_class": xc,
            "exit_type": xt, "stop_exit_ref": sxr, "result_per_share": rps, "net": net,
            "R_real": real, "R_budget": None if net is None else net / (F(A) / 100),
            "R_stop": rps / real if real > 0 else None, "adv_exit_ref": None,
            "adv_exit_price": None, "adv_net": None, "flags": sorted(flags)}


def ap(row, ep, xp, rps, net, date=A2, A=25000, flags=(), xc=IDZ):
    """Paper file. row = (side, shares, stop, entry, exit bar, exit ref, type, stop ref)."""
    side, sh, stop, er, xb, xr, xt, sxr = row
    return say(_at(date, side, sh, stop, "09:35", er, xb, xr, xt, sxr, ("0", "0", "0.0005"),
                   IDZ, xc, flags, A, True), ep, xp, rps, net)


def ax(row, ep, xp, rps, net, leg, cost=S1, date=A2, A=25000, flags=(), eb="09:36", lvl="E1",
       xc=None, adv=None):
    """-exec file. leg names the cost of the exit order: s_out, s_stop or none, as stated in
    the row that calls this. adv = (reference, price, net) of SX-adv."""
    side, sh, stop, er, xb, xr, xt, sxr = row
    slip = {"s_out": cost[1], "s_stop": cost[2], "none": "0"}[leg]
    if xc is None:
        xc = SCH if xt == "scheduled" else RL
    t = say(_at(date, side, sh, stop, eb, er, xb, xr, xt, sxr, (cost[0], slip, cost[3]),
                IDZ if lvl == "E0" else NBO, xc, flags, A, net is not None), ep, xp, rps, net)
    if adv:
        ref, px, an = adv
        assert F(px) == F(ref) - side * F(cost[2])
        if an is not None:
            assert F(an) == sh * (side * (F(px) - F(ep)) - 2 * F(cost[3]))
        t.update(adv_exit_ref=F(ref), adv_exit_price=F(px), adv_net=None if an is None else F(an))
        t["_why"] += " (SX-adv %s%s)" % (px, "" if an is None else ", net " + an)
    return t


def an(which, row, level, target, move, net, A=25000.0, date=A2, flags=(), multiple=None):
    """Notebook file, doubles in the coded order. level and target are the rebuilt stop and
    target, stated to the last digit; the exit reference is the level when the stop or the target is
    hit. multiple: the target multiple of the 2025 notebook when a test input sets one."""
    side, sh, stop, er, xb, xr, xt, sxr = row
    e, s = float(er), float(stop)
    ratio = abs(s / e - 1)
    lv = e * (1 - ratio) if side == 1 else e * (1 + ratio)
    m = 10.0 if multiple is None else multiple
    tg = e * (1 + m * ratio) if side == 1 else e * (1 - m * ratio)
    assert repr(lv) == level and repr(tg) == target, (lv, tg)
    q = min(A * 0.01 / (e * ratio), 4 * A / e)
    assert math.floor(q) == sh, q
    x = lv if sxr == "resting_level" else tg if xt == "target" else float(xr)
    mv = x - e if side == 1 else e - x
    n = sh * mv - sh * 0.0005 * 2
    assert near(mv, move) and near(n, net), (mv, n)
    return {"date": date, "side": side, "shares": sh, "entry_bar": "09:35", "entry_ref": e,
            "entry_price": e, "entry_class": IDZ, "stop": lv,
            "target": tg if which == "A-nb2026" or multiple else None, "exit_bar": xb, "exit_ref": x,
            "exit_price": x, "exit_class": IDZ, "exit_type": xt, "stop_exit_ref": sxr,
            "result_per_share": mv - 0.001, "net": n, "flags": sorted(flags), "_ratio": ratio,
            "_why": "%s: in %s, out %r, x %d less commission = %s"
                    % ("long" if side == 1 else "short", er, x, sh, net)}


def a_open(row, date=A2, eb="09:36", lvl="E1", cost=S1, flags=()):
    """An A trade whose outcome is unknown: the entry, and null in every exit field."""
    side, sh, stop, er = row
    paper = lvl == "paper"
    t = _at(date, side, sh, stop, eb, er, eb, er, None, None,
            ("0" if paper else cost[0], "0", "0"), NBO if lvl == "E1" else IDZ, None, flags, 25000, False)
    for k in ("exit_bar", "exit_ref", "exit_price", "exit_class", "result_per_share", "R_stop"):
        t[k] = None
    t["_why"] = "in %s, no exit is modelled" % float(t["entry_price"])
    return t


def asn(trades, side, stop, pref, rule, A=25000, **kw):
    """Strategy A session, paper or -exec."""
    s = ses(trades, sorted({x for t in trades for x in t["flags"]} | set(kw.pop("flags", ()))),
            A=A, **kw)
    s.update(direction=side, stop=None if stop is None else F(stop),
             P_ref=None if pref is None else F(pref),
             R_plan=None if stop is None else side * (F(pref) - F(stop)), size_rule=rule)
    return s


def nsn(trades, side, A=25000.0):
    net = sum(t["net"] for t in trades)
    s = {"row": "processed", "A": A, "net": net, "ret": net / A, "aum": A + net,
         "direction": side, "flags": sorted({x for t in trades for x in t["flags"]})}
    if trades:
        s["stop_ratio"] = trades[0]["_ratio"]
    return s


NB1 = {"row": "first", "A": None, "net": None, "ret": None, "aum": 25000, "direction": None,
       "stop_ratio": None, "flags": []}


def xrun(first, lvl="E1", cost="S1", margin="M-1x", dl=("1", "0", "1", "1"), lam=None, test=None, **ov):
    """The run of an -exec file. cost and margin: a scenario name, the whole object, or None when a
    test input (IC-89) takes its place."""
    r = {"first": first, "entry_level": lvl, "delays": dict(zip(("feed", "wait", "proc", "tx"), dl)),
         "cost": {"scenario": cost} if isinstance(cost, str) else cost and dict(cost),
         "margin": {"scenario": margin} if isinstance(margin, str) else margin and dict(margin)}
    if test is not None:
        r["test"] = test
    if lam:
        r["lambda_stop"] = lam
    if ov:
        r["overrides"] = ov
    return r


def ra(first=A2, **kw):
    return xrun(first, lam="2", **kw)


def rp(first=A2, **ov):
    return r_paper(first, **ov)


# ---------------------------------------------------------------- orders

def ts(hhmm, sec="0"):
    """A timestamp: a clock minute plus seconds, with a decimal part only when there is one."""
    n = ff.t2m(hhmm) * 60 + Decimal(sec)
    w = int(n)
    out = "%02d:%02d:%02d" % (w // 3600, w // 60 % 60, w % 60)
    frac = (n - w).normalize()
    return out if frac == 0 else out + str(frac)[1:]


def od(kind, side, sh, tau, fill=None, outcome="filled", gap=None, fc=None, life="F-AX3",
       expiry=None, date=T, lvl="E1", dl=("1", "0", "1", "1"), eq="known"):
    """One order row. tau is the end of the decision bar; fill = (bar, open)."""
    if lvl == "E0":
        dl = ("0", "0", "0", "0")
    f_, w, p, x = [Decimal(v) for v in dl]
    ref = {"E0": 0, "E1": 60}[lvl]
    o = {"date": date, "kind": kind, "side": side, "shares": sh, "equity_status": eq,
         "decision_bar_end_ts": ts(tau), "data_available_ts": ts(tau, f_),
         "decision_ts": ts(tau, f_ + w), "order_submit_ts": ts(tau, f_ + w + p),
         "order_live_ts": ts(tau, f_ + w + p + x), "fill_ref_bar_start_ts": ts(tau, ref),
         "lifetime_rule": life if kind == "open" else None,
         "entry_expiry_ts": (expiry or ts(tau, ref + 60)) if kind == "open" else None,
         "outcome": outcome, "gap_class": gap, "fill_ts": None, "ref_price": None,
         "fill_class": None}
    if fill:
        o.update(fill_ts=ts(fill[0]), ref_price=F(fill[1]),
                 fill_class=fc or {"E0": IDZ, "E1": NBO}[lvl])
    return o


def od_stop(side, sh, live, nxt, px, date=A2, eq="known"):
    """The closing order after a fill at or beyond the stop."""
    return {"date": date, "kind": "close", "side": side, "shares": sh, "equity_status": eq,
            "decision_bar_end_ts": None, "data_available_ts": None, "decision_ts": None,
            "order_submit_ts": None, "order_live_ts": live, "fill_ref_bar_start_ts": ts(nxt),
            "lifetime_rule": None, "entry_expiry_ts": None, "outcome": "filled",
            "gap_class": None, "fill_ts": ts(nxt), "ref_price": F(px), "fill_class": CBS}


# ---------------------------------------------------------------- Strategy B

def bx(row, sh, ep, xp, rps, net, cost=S1, date=T, lvl="E1", flags=None, xc=None, ec=None):
    """-exec file. Entry orders pay s_in; signal and scheduled exits pay s_out (SPEC 5.1)."""
    side, eb, er, xb, xr, xt = row
    e, x = F(er) + side * F(cost[0]), F(xr) - side * F(cost[1])
    rp_ = side * (x - e) - 2 * F(cost[3])
    ec_, ec = ec or {"E0": IDZ, "E1": NBO}[lvl], {"E0": IDZ, "E1": NBO}[lvl]
    return say({"date": date, "side": side, "shares": sh, "entry_bar": eb, "entry_ref": F(er),
                "entry_price": e, "entry_class": ec_, "exit_bar": xb, "exit_ref": F(xr),
                "exit_price": x, "exit_class": xc or {"signal": ec, "scheduled": SCH}[xt],
                "exit_type": xt, "result_per_share": rp_,
                "net": None if sh is None or net is None else sh * rp_,
                "flags": sorted(flags if flags is not None
                                else {"signal": [], "scheduled": [APX]}[xt])}, ep, xp, rps, net)


def bp(row, sh, ep, xp, rps, net, date=T, flags=(), xc=IDP, ec=IDP):
    """Paper file. ec = NBO when an extended order lifetime prices the entry at a later bar's open."""
    return say(b1.tp(row, sh, date=date, flags=flags, ec=ec, xc=xc, priced=net is not None), ep, xp, rps,
               net)


def bopen(side, sh, eb, er, paper=False):
    """A B trade whose outcome is unknown: the entry, and null in every exit field."""
    t = b1.held(side, sh, eb, er)
    if paper:
        t.update(entry_price=F(er) + side * F("0.001"), entry_class=IDP)
        t["_why"] = "in %s, no exit is modelled" % float(t["entry_price"])
    return t


def bc(row, sh, net):
    """Code file: net after two commissions of max(0.35, 0.0035 x shares)."""
    t = b1.tc(row, sh)
    t["entry_class"] = t["exit_class"] = IDP                      # IC-47
    return say(t, row[2], row[4], str(float(row[0] * (F(row[4]) - F(row[2])))), net)


def bsn(trades, flags=(), **kw):
    return ses(trades, sorted({x for t in trades for x in t["flags"]} | set(flags)), **kw)


def base(oday, pc, pcs="last_bar"):
    return {"Oday": F(oday), "pc_status": pcs, "PC_raw": F(pc), "PC": F(pc)}


def vol(N):
    return {"vol_window_status": "complete", "sigma_d": N["sd"]}


def undecided(**kw):
    """The decision at which modelling stops (IC-58)."""
    return dict(UNRES, position_before=0, flags=[], **kw)


COMPLETE = {"band_window_status": "complete", "window_dates": WIN, "passed_over": []}
OK0 = {"sigma": S64, "UB": F("134.0625"), "LB": F("129.9375"), "band_window_status": "complete"}
N_STD = b1.N_STD                  # P 757, P2 1462, X2 757, C 758, CP2 1292, CM2 1307
WH = {"withheld": "F-B12", "class": None}
WI = {"withheld": "F-B12", "class": "incomplete"}


# ---------------------------------------------------------------- fixture files

class Sx(b1.Fx):
    def __init__(self, fid, title):
        super().__init__(fid, title)
        self.o["not_applicable"] = []

    def acase(self, name, note, days, cal=2, gaps=None, halts=None, second=None):
        """A Strategy A case. A date that is not in days is flat at 100.00 (no direction)."""
        d = {c[0]: {"use": "flat"} for c in CA[:cal]}
        d.update(days)
        inp = {"calendar": [list(c) for c in CA[:cal]], "days": d}
        if any("use" in x for x in d.values()):
            inp["templates"] = FLAT
        for k, v in (("gaps", gaps), ("halts", halts), ("second", second)):
            if v:
                inp[k] = v
        self.o["cases"].append({"case": name, "note": note, "input": inp, "runs": []})
        self.raw.append((name, inp, []))
        return self

    def write(self):
        audit(self)
        p = os.path.join(HERE, "S", self.o["fixture"] + ".json")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(self.o, f, indent=1, ensure_ascii=False)
            f.write("\n")


class _Part:
    """The Strategy B runs of a fixture, for the typing check of build_B1. The second source is
    left out of the bars the literals are read from; as_recovered (S-18) puts a recovered bar in.
    build_B1 takes every paper entry for a close. A paper entry at an extended price is the open of
    its bar, so those trades are checked here."""

    def __init__(self, fx):
        self.o, self.raw = fx.o, []
        for n, i, runs in fx.raw:
            bars = {(r[0], r[1]): r[2:] for r in ff.expand(i)["primary"]}
            out = []
            for specs, run, e in runs:
                if specs[0] not in ALL_B:
                    continue
                late = [t for t in e.get("trades") or [] if specs[0] in PAPER and t["entry_class"] == NBO]
                for t in late:
                    assert F(bars[(t["date"], t["entry_bar"])][0]) == t["entry_ref"], (n, specs)
                    assert F(bars[(t["date"], t["exit_bar"])][3]) == t["exit_ref"], (n, specs)
                out.append((specs, run, dict(e, trades=[t for t in e.get("trades") or []
                                                        if not any(t is x for x in late)])))
            self.raw.append((n, {k: v for k, v in i.items() if k != "second"}, out))


def audit(fx):
    """Each literal price against the bar it names. Finds typing errors; decides nothing."""
    b1.audit(_Part(fx))
    for name, inp, runs in fx.raw:
        bars = {(r[0], r[1]): r[2:] for r in ff.expand(inp)["primary"]}
        for specs, run, e in runs:
            for t in e.get("trades") or []:
                for k, b_ in (("entry_participation", "entry_bar"), ("exit_participation", "exit_bar")):
                    if t.get(k) is not None:
                        assert t[k] * bars[(t["date"], t[b_])][4] == t["shares"], (name, specs, k)
            if specs[0] in ALL_B:
                continue
            paper, where = specs[0] in A_PAPER, (fx.o["fixture"], name, specs[0])
            for t in e.get("trades") or []:
                assert F(bars[(t["date"], t["entry_bar"])][0]) == F(str(t["entry_ref"])), where
                if t["exit_bar"] is None:
                    continue
                o, h, l, c = [F(x) for x in bars[(t["date"], t["exit_bar"])][:4]]
                x = F(str(t["exit_ref"])) if isinstance(t["exit_ref"], float) else t["exit_ref"]
                if t["exit_type"] == "scheduled":
                    assert x == c, (where, x, c)
                elif t["stop_exit_ref"] in ("gap_open", "next_bar_open_scenario"):
                    assert x == o, (where, x, o)
                else:
                    assert near(l, x) or near(h, x) or l <= x <= h, (where, x, l, h)
                if t.get("adv_exit_ref") is not None:
                    _, h0, l0, _ = [F(v) for v in bars[(t["date"], t["entry_bar"])][:4]]
                    assert t["adv_exit_ref"] in (l0, h0, o), where
            for d, s in (e.get("sessions") or {}).items():
                if s.get("P_ref") is None:
                    continue
                q = bars[(d, "09:35")][0] if paper else bars[(d, "09:34")][3]
                assert F(q) == s["P_ref"], (where, d, q)
                five = [bars[(d, m)] for m in ("09:30", "09:31", "09:32", "09:33", "09:34")]
                assert s["stop"] in (min(F(v[2]) for v in five), max(F(v[1]) for v in five)), where


FX = []


def fixture(fid, title):
    FX.append(Sx(fid, title))
    return FX[-1]


# ================================================================ S-1

f = fixture("S-1", "Strategy A: a bar exactly at the stop, and one cent short of it")
LVL = "resting_level"


def s1(name, note, five, b35, b36, mid, touch, after, last):
    f.acase(name, note + " Day 1 is flat: the notebooks skip it.", {A2: aday(
        five, [("09:35", "09:35", b35), ("09:36", "09:36", b36), ("09:37", "10:59", mid),
               ("11:01", "15:58", after), ("15:59", "15:59", last)], {"11:00": touch})})


def s1run(why_p, why_n, why_x, tp_, tn, tx_, side, stop, pp, px):
    f.run(A_PAPER, rp(), why_p, [tp_], {A2: asn([tp_], side, stop, pp, "risk")})
    for sid, t in zip(NB, tn):
        f.run([sid], {}, why_n, [t], {A1: NB1, A2: nsn([t], side)})
    f.run(A_EXEC, ra(), why_x, [tx_], {A2: asn([tx_], side, stop, px, "risk")},
          orders=[od("open", side, tx_["shares"], "09:35", ("09:36", str(float(tx_["entry_ref"]))),
                     date=A2)])


L1T = "Paper: R = 100.50 - 99.00 = 1.50, 166 = floor(250/1.50). "
L1X = "E1, S1: R_plan = 100.25 - 99.00 = 1.25, 200 = 250/1.25 (the cap term is 249.4). "
L1N = "99/100.5 in doubles rebuilds the stop as 99.0; 166 = floor(166.67). "
s1("long, low at the stop", "Long, stop 99.00. The low of bar 11:00 is 99.00; it opens at 100.70 and "
   "the price recovers.", AL, "100.50", "100.60", "100.70", ("100.70", "100.70", "99.00", "99.40"),
   "100.90", "101.00")
r = (1, 166, "99.00", "100.50", "11:00", "99.00", "stop", LVL)
s1run(L1T + "The low equals the stop: touched, and filled at the stop.", L1N + "99.0 <= 99.0: the stop "
      "test is a touch.", L1X + "The low equals the stop: triggered (L <= S).",
      ap(r, "100.50", "99.00", "-1.501", "-249.166"),
      [an(n, r, "99.0", "115.50000000000004", -1.5, -249.166) for n in NB],
      ax((1, 200, "99.00", "100.60", "11:00", "99.00", "stop", LVL), "100.61", "98.99", "-1.627",
         "-325.4", "s_stop"), 1, "99.00", "100.50", "100.25")
s1("long, one cent short", "The same day. The low of bar 11:00 is 99.01.", AL, "100.50", "100.60",
   "100.70", ("100.70", "100.70", "99.01", "99.40"), "100.90", "101.00")
r = (1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None)
s1run(L1T + "99.01 does not reach 99.00: held to the last close.", L1N + "99.01 is above it: held.",
      L1X + "99.01 does not reach 99.00: held to the close.",
      ap(r, "100.50", "101.00", "0.499", "82.834"),
      [an(n, r, "99.0", "115.50000000000004", 0.5, 82.834) for n in NB],
      ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99",
         "0.373", "74.6", "s_out", flags=[APX]), 1, "99.00", "100.50", "100.25")
S1T = "Paper: R = 101.00 - 99.50 = 1.50, 166 = floor(250/1.50). "
S1X = "E1, S1: R_plan = 101.00 - 99.75 = 1.25, 200 = 250/1.25 (the cap term is 250.6). "
S1N = "101/99.5 in doubles rebuilds the stop as 101.0; 166 = floor(166.67). "
s1("short, high at the stop", "Short, stop 101.00. The high of bar 11:00 is 101.00; it opens at 99.30 "
   "and the price falls back.", AS, "99.50", "99.40", "99.30", ("99.30", "101.00", "99.30", "100.60"),
   "99.10", "98.80")
r = (-1, 166, "101.00", "99.50", "11:00", "101.00", "stop", LVL)
s1run(S1T + "The high equals the stop: touched, and filled at the stop.", S1N + "101.0 >= 101.0: the "
      "stop test is a touch.", S1X + "The high equals the stop: triggered (H >= S).",
      ap(r, "99.50", "101.00", "-1.501", "-249.166"),
      [an(n, r, "101.0", "84.50000000000004", -1.5, -249.166) for n in NB],
      ax((-1, 200, "101.00", "99.40", "11:00", "101.00", "stop", LVL), "99.39", "101.01", "-1.627",
         "-325.4", "s_stop"), -1, "101.00", "99.50", "99.75")
s1("short, one cent short", "The same day. The high of bar 11:00 is 100.99.", AS, "99.50", "99.40",
   "99.30", ("99.30", "100.99", "99.30", "100.60"), "99.10", "98.80")
r = (-1, 166, "101.00", "99.50", "15:59", "98.80", "scheduled", None)
s1run(S1T + "100.99 does not reach 101.00: held to the last close.", S1N + "100.99 is below it: held.",
      S1X + "100.99 does not reach 101.00: held to the close.",
      ap(r, "99.50", "98.80", "0.699", "116.034"),
      [an(n, r, "101.0", "84.50000000000004", 0.7, 116.034) for n in NB],
      ax((-1, 200, "101.00", "99.40", "15:59", "98.80", "scheduled", None), "99.39", "98.81", "0.573",
         "114.6", "s_out", flags=[APX]), -1, "101.00", "99.50", "99.75")
s1("long, the rebuilt stop lies below the decimal", "Long, stop 120.40, notebook and paper entry "
   "131.40. The low of bar 11:00 is 120.40, the low of the opening range to the cent.",
   rng("130.00", "131.20", "120.40", "131.00"), "131.40", "131.50", "131.60",
   ("131.60", "131.60", "120.40", "125.00"), "131.80", "132.00")
s1run("Paper: R = 131.40 - 120.40 = 11.00, 22 = floor(250/11.00 = 22.73). Exact decimals: 120.40 "
      "touches 120.40.", "131.4 x (1 - |120.4/131.4 - 1|) is 120.39999999999999 in doubles. The low "
      "120.4 is above it, so the coded test low <= stop_price is false: held to the last close.",
      "E1, S1: R_plan = 131.00 - 120.40 = 10.60, 23 = floor(250/10.60 = 23.58). Exact decimals: "
      "triggered.", ap((1, 22, "120.40", "131.40", "11:00", "120.40", "stop", LVL), "131.40", "120.40",
                       "-11.001", "-242.022"),
      [an(n, (1, 22, "120.40", "131.40", "15:59", "132.00", "scheduled", None), "120.39999999999999",
          "241.4000000000001", 0.6, 13.178) for n in NB],
      ax((1, 23, "120.40", "131.50", "11:00", "120.40", "stop", LVL), "131.51", "120.39", "-11.127",
         "-255.921", "s_stop"), 1, "120.40", "131.40", "131.00")
s1("short, the rebuilt stop lies above the decimal", "Short, stop 101.00, notebook and paper entry "
   "99.25. The high of bar 11:00 is 101.00, the high of the opening range to the cent.", AS, "99.25",
   "99.40", "99.30", ("99.30", "101.00", "99.30", "100.60"), "99.10", "98.80")
s1run("Paper: R = 101.00 - 99.25 = 1.75, 142 = floor(250/1.75 = 142.86). Exact decimals: 101.00 "
      "touches 101.00.", "99.25 x (1 + |101/99.25 - 1|) is 101.00000000000001 in doubles. The high "
      "101.0 is below it, so the coded test high >= stop_price is false: held to the last close.",
      S1X + "Exact decimals: triggered.",
      ap((-1, 142, "101.00", "99.25", "11:00", "101.00", "stop", LVL), "99.25", "101.00", "-1.751",
         "-248.642"),
      [an(n, (-1, 142, "101.00", "99.25", "15:59", "98.80", "scheduled", None), "101.00000000000001",
          "81.74999999999989", 0.45, 63.758) for n in NB],
      ax((-1, 200, "101.00", "99.40", "11:00", "101.00", "stop", LVL), "99.39", "101.01", "-1.627",
         "-325.4", "s_stop"), -1, "101.00", "99.25", "99.75")
f.na(ALL_B, "Strategy B has no resting stop; its stops are read at decisions (SPEC 4.1, 4.2).")

# ================================================================ S-2

f = fixture("S-2", "Four different costs: which one each leg pays")
W2 = ("s_in 0.03, s_out 0.005, s_stop 0.05, c 0.001 a share on each side. ")
R2 = "R_plan 1.25, 200 shares. "


def s2(name, note, side, row, lits, leg, why, bars, last, adv=None, flags=(), xc=None):
    five, stop, pref, b35 = (AL, "99.00", "100.25", "100.50") if side == 1 else \
        (AS, "101.00", "99.75", "99.50")
    o36, xb, xr, xt, sxr = row
    mid, aft = ("100.70", "100.90") if side == 1 else ("99.20", "99.10")
    f.acase(name, note, {A2: aday(five, [("09:35", "09:35", b35), ("09:36", "09:36", o36),
                                         ("09:37", "10:59", mid), ("11:00", "15:58", aft),
                                         ("15:59", "15:59", last)], bars)})
    t = ax((side, 200, stop, o36, xb, xr, xt, sxr), *lits, leg=leg, cost=FOUR, adv=adv, flags=flags,
           xc=xc)
    oo = [od("open", side, 200, "09:35", ("09:36", o36), date=A2)]
    if adv:
        oo.append(od_stop(side, 200, "09:36:02", "09:37", xr))
    f.run(A_EXEC, ra(**RUN_FOUR), W2 + R2 + why, [t], {A2: asn([t], side, stop, pref, "risk")},
          orders=oo)


s2("long, stop at its level", "Entry 100.60 at bar 09:36, stop 99.00. Bar 11:00 opens at 100.70 and "
   "falls to 98.80.", 1, ("100.60", "11:00", "99.00", "stop", LVL),
   ("100.63", "98.95", "-1.682", "-336.4"), "s_stop", "The entry pays s_in, the stop s_stop below its "
   "own level.", {"11:00": ("100.70", "100.70", "98.80", "99.40")}, "101.00")
s2("long, stop after a gap", "The same entry. Bar 11:00 opens at 98.50, beyond the stop.", 1,
   ("100.60", "11:00", "98.50", "stop", "gap_open"), ("100.63", "98.45", "-2.182", "-436.4"), "s_stop",
   "min(99.00, 98.50) = 98.50, less s_stop.", {"11:00": ("98.50", "99.50", "98.40", "99.40")}, "101.00")
s2("long, target", "The same entry. T = 100.60 + 10 x 1.60 = 116.60; bar 11:00 trades to 116.61.", 1,
   ("100.60", "11:00", "116.60", "target", None), ("100.63", "116.60", "15.968", "3193.6"), "none",
   "A limit fill at T pays no slippage, only commission. T is counted from the reference 100.60, not "
   "from 100.63.", {"11:00": ("110.00", "116.61", "109.00", "115.00")}, "101.00")
s2("long, scheduled exit", "The same entry, held to the last close, 101.00.", 1,
   ("100.60", "15:59", "101.00", "scheduled", None), ("100.63", "100.995", "0.363", "72.6"), "s_out",
   "The scheduled exit pays s_out.", None, "101.00", flags=[APX])
s2("long, filled beyond the stop", "Bar 09:36 opens at 98.90, below the stop 99.00; its low is 98.60. "
   "Bar 09:37 opens at 99.25.", 1, ("98.90", "09:37", "99.25", "through_stop", "next_bar_open_scenario"),
   ("98.93", "99.20", "0.268", "53.6"), "s_stop", "The entry pays s_in, the closing order s_stop on both "
   "scenarios: SX-next 99.25, SX-adv min(98.60, 99.25). R_real = 98.90 - 99.00 = -0.10, before s_in.",
   {"09:36": ("98.90", "99.30", "98.60", "99.20"), "09:37": ("99.25", "99.25", "99.25", "99.25")},
   "101.00", adv=("98.60", "98.55", "-76.4"), flags=["filled_through_stop"], xc=CBS)
s2("short, stop at its level", "Entry 99.30 at bar 09:36, stop 101.00. Bar 11:00 opens at 99.20 and "
   "rises to 101.20.", -1, ("99.30", "11:00", "101.00", "stop", LVL),
   ("99.27", "101.05", "-1.782", "-356.4"), "s_stop", "A short sells s_in lower and buys back s_stop "
   "above the stop.", {"11:00": ("99.20", "101.20", "99.20", "100.60")}, "98.80")
s2("short, stop after a gap", "The same entry. Bar 11:00 opens at 101.60, beyond the stop.", -1,
   ("99.30", "11:00", "101.60", "stop", "gap_open"), ("99.27", "101.65", "-2.382", "-476.4"), "s_stop",
   "max(101.00, 101.60) = 101.60, plus s_stop.", {"11:00": ("101.60", "101.70", "100.40", "100.60")},
   "98.80")
s2("short, target", "The same entry. T = 99.30 - 10 x 1.70 = 82.30; bar 11:00 trades to 82.29.", -1,
   ("99.30", "11:00", "82.30", "target", None), ("99.27", "82.30", "16.968", "3393.6"), "none",
   "A limit fill at T pays no slippage.", {"11:00": ("90.00", "90.50", "82.29", "84.00")}, "98.80")
s2("short, scheduled exit", "The same entry, held to the last close, 98.80.", -1,
   ("99.30", "15:59", "98.80", "scheduled", None), ("99.27", "98.805", "0.463", "92.6"), "s_out",
   "The scheduled exit pays s_out.", None, "98.80", flags=[APX])
s2("short, filled beyond the stop", "Bar 09:36 opens at 101.15, above the stop 101.00; its high is "
   "101.50. Bar 09:37 opens at 100.80.", -1,
   ("101.15", "09:37", "100.80", "through_stop", "next_bar_open_scenario"),
   ("101.12", "100.85", "0.268", "53.6"), "s_stop", "SX-next 100.80, SX-adv max(101.50, 100.80), both "
   "plus s_stop.", {"09:36": ("101.15", "101.50", "100.60", "100.70"),
                    "09:37": ("100.80", "100.80", "100.80", "100.80")}, "98.80",
   adv=("101.50", "101.55", "-86.4"), flags=["filled_through_stop"], xc=CBS)


def s2b(name, note, segs, rows, lits, ds, acts, total):
    f.case(name, note, {T: day(("09:30", "09:58", "132.00", 1000), *segs)})
    tr = [bx(r, 757, *l, cost=FOUR) for r, l in zip(rows, lits)]
    assert sum(t["net"] for t in tr) == F(total)
    oo = [od("open", rows[0][0], 757, "10:00", ("10:01", rows[0][2])),
          od("close", rows[0][0], 757, "10:30", ("10:31", rows[0][4])),
          od("open", rows[1][0], 757, "11:00", ("11:01", rows[1][2])),
          od("close", rows[1][0], 757, "11:30", ("11:31", rows[1][4])),
          od("open", rows[2][0], 757, "11:30", ("11:31", rows[2][2]))]
    why = (W2 + "Every entry pays s_in; the signal exit at 10:30, the closing half of the reversal at "
           "11:30 and the scheduled exit pay s_out; s_stop is never paid. 757 = floor(100000/132); in "
           "B2-exec cap_d = 1.00 binds.")
    f.run(X1, xrun(T, **RUN_FOUR), why, tr, {T: bsn(tr, **base("132.00", "132.00"))},
          {T: acted(ds, acts)}, orders=oo)
    f.run(X2, xrun(T, **RUN_FOUR), why, tr,
          {T: bsn(tr, **dict(base("132.00", "132.00"), **vol(N_STD)))}, {T: acted(ds, acts)}, orders=oo)


H = ("132.00", 1000, 29)
s2b("long, short, long", "Long at 10:00, closed by the 10:30 decision (133.00, inside the band and "
    "below the long stop), short at 11:00, reversed at 11:30, held to the close.",
    [("09:59", "09:59", "135.00", 1), ("10:00", "10:00", "135.10", 1), ("10:01", "10:28", "135.20", 1),
     ("10:29", "10:29", "133.00", 1), ("10:30", "10:30", "133.05", 1), ("10:31", "10:58", "133.10", 1),
     ("10:59", "10:59", "129.00", 1), ("11:00", "11:00", "128.90", 1), ("11:01", "11:28", "128.80", 1),
     ("11:29", "11:29", "135.50", 1), ("11:30", "11:30", "135.60", 1), ("11:31", "15:58", "135.70", 1),
     ("15:59", "15:59", "137.00", 1)],
    [(1, "10:01", "135.20", "10:31", "133.10", "signal"),
     (-1, "11:01", "128.80", "11:31", "135.70", "signal"),
     (1, "11:31", "135.70", "15:59", "137.00", "scheduled")],
    [("135.23", "133.095", "-2.137", "-1617.709"), ("128.77", "135.705", "-6.937", "-5251.309"),
     ("135.73", "136.995", "1.263", "956.091")],
    {"10:00": dc("135.00", S64, "132.00", "132.00", vw(H, ("135.00", 1, 1))),
     "10:30": dc("133.00", S64, "132.00", "132.00",
                 vw(H, ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28), ("133.00", 1, 1))),
     "11:00": dc("129.00", S64, "132.00", "132.00",
                 vw(H, ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28), ("133.00", 1, 1),
                    ("133.05", 1, 1), ("133.10", 1, 28), ("129.00", 1, 1))),
     "11:30": dc("135.50", S64, "132.00", "132.00",
                 vw(H, ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28), ("133.00", 1, 1),
                    ("133.05", 1, 1), ("133.10", 1, 28), ("129.00", 1, 1), ("128.90", 1, 1),
                    ("128.80", 1, 28), ("135.50", 1, 1)))},
    {"10:00": (0, "open_long"), "10:30": (1, "close"), "11:00": (0, "open_short"),
     "11:30": (-1, "reverse_to_long")}, "-5912.927")
s2b("short, long, short", "Mirrored, with other prices: short at 10:00, closed by the 10:30 decision "
    "(131.00), long at 11:00, reversed at 11:30, held to the close.",
    [("09:59", "09:59", "129.00", 1), ("10:00", "10:00", "128.90", 1), ("10:01", "10:28", "128.80", 1),
     ("10:29", "10:29", "131.00", 1), ("10:30", "10:30", "130.90", 1), ("10:31", "10:58", "130.80", 1),
     ("10:59", "10:59", "135.00", 1), ("11:00", "11:00", "135.10", 1), ("11:01", "11:28", "135.20", 1),
     ("11:29", "11:29", "128.50", 1), ("11:30", "11:30", "128.40", 1), ("11:31", "15:58", "128.20", 1),
     ("15:59", "15:59", "127.00", 1)],
    [(-1, "10:01", "128.80", "10:31", "130.80", "signal"),
     (1, "11:01", "135.20", "11:31", "128.20", "signal"),
     (-1, "11:31", "128.20", "15:59", "127.00", "scheduled")],
    [("128.77", "130.805", "-2.037", "-1542.009"), ("135.23", "128.195", "-7.037", "-5327.009"),
     ("128.17", "127.005", "1.163", "880.391")],
    {"10:00": dc("129.00", S64, "132.00", "132.00", vw(H, ("129.00", 1, 1))),
     "10:30": dc("131.00", S64, "132.00", "132.00",
                 vw(H, ("129.00", 1, 1), ("128.90", 1, 1), ("128.80", 1, 28), ("131.00", 1, 1))),
     "11:00": dc("135.00", S64, "132.00", "132.00",
                 vw(H, ("129.00", 1, 1), ("128.90", 1, 1), ("128.80", 1, 28), ("131.00", 1, 1),
                    ("130.90", 1, 1), ("130.80", 1, 28), ("135.00", 1, 1))),
     "11:30": dc("128.50", S64, "132.00", "132.00",
                 vw(H, ("129.00", 1, 1), ("128.90", 1, 1), ("128.80", 1, 28), ("131.00", 1, 1),
                    ("130.90", 1, 1), ("130.80", 1, 28), ("135.00", 1, 1), ("135.10", 1, 1),
                    ("135.20", 1, 28), ("128.50", 1, 1)))},
    {"10:00": (0, "open_short"), "10:30": (-1, "close"), "11:00": (0, "open_long"),
     "11:30": (1, "reverse_to_short")}, "-5988.627")
f.na(A_PAPER + NB + PAPER + CODE, "The file has no cost scenario: its costs are fixed in its own rules "
     "(SPEC 1.1, 1.3, 4.1, 4.10).")

# ================================================================ S-3

f = fixture("S-3", "Each sensitivity applies to its own class of gap only")
OUT3 = [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60"), ("09:37", "15:58", "100.70"),
        ("15:59", "15:59", "101.00")]
f.acase("A: SG-nextbar, a halt", "Long decided at 09:35:01. A halt runs from 09:35:30 to 09:50:00, after "
        "the decision. Bars 09:36 to 09:49 are missing, G-halt; bar 09:50 exists.",
        {A2: aday(AL, OUT3, omit=["09:36-09:49"])}, gaps=[[A2, "09:36-09:49", "G-halt"]],
        halts=[{"date": A2, "start": "09:35:30", "end": "09:50:00"}])
for life in ("SG-nextbar", "F-AX3"):
    f.run(A_EXEC, ra(**({"lifetime_rule": life} if life != "F-AX3" else {})),
          "The order is sent and finds no print in its lifetime: execution_unobservable, no recorded "
          "return. " + ("SG-nextbar extends a G-notrade gap only, so the open of bar 09:50 is not used, "
                        "and the row shows the run's setting with the F-AX3 expiry (IC-22, IC-53)."
                        if life != "F-AX3" else "The same day under the rule of record."), [],
          {A2: asn([], 1, "99.00", "100.25", "risk", flags=[XU], status="unpriced",
                   ctx=["fill_reference"])},
          orders=[od("open", 1, 200, "09:35", outcome="unobservable", gap="G-halt", life=life,
                     expiry="09:37:00", date=A2)], cell={"class": "incomplete", "unpriced_own": [A2]})
f.acase("A: SG-reopen, a verified no-trade minute", "Long decided at 09:35:01. Bar 09:36 is missing, "
        "G-notrade; bar 09:37 opens at 100.70. There is no halt record.",
        {A2: aday(AL, OUT3, omit=["09:36"])}, gaps=[[A2, "09:36", "G-notrade"]])
for life in ("SG-reopen", "F-AX3"):
    f.run(A_EXEC, ra(**({"lifetime_rule": life} if life != "F-AX3" else {})),
          "The order expires at 09:37:00 without a print: no modelled fill, zero return. "
          + ("SG-reopen extends a G-halt gap only, so the open of bar 09:37 is not used."
             if life != "F-AX3" else "The same day under the rule of record."), [],
          {A2: asn([], 1, "99.00", "100.25", "risk", flags=[EXP])},
          orders=[od("open", 1, 200, "09:35", outcome="expired", gap="G-notrade", life=life,
                     expiry="09:37:00", date=A2)], cell={"class": "complete"})
NOB = {"direction": None, "stop": None, "P_ref": None, "R_plan": None, "size_rule": None}
for cls, life in (("G-halt", "SG-nextbar"), ("G-notrade", "SG-reopen")):
    f.acase("A: bar 09:35 missing, " + cls, "Bar 09:35, the paper files' entry bar, is missing, %s.%s"
            % (cls, " A halt covers it, 09:35:00 to 09:36:00." if cls == "G-halt" else ""),
            {A2: aday(AL, OUT3, omit=["09:35"])}, gaps=[[A2, "09:35", cls]],
            halts=[{"date": A2, "start": "09:35:00", "end": "09:36:00"}] if cls == "G-halt" else None)
    f.run(A_PAPER, rp(lifetime_rule=life), "Bar 09:35 is an opening input of a paper file and never a "
          "missing fill reference: no trade by a verified fact, zero return. The file carries "
          "lifetime_rule = %s and it has no effect (reading of the file)." % life, [],
          {A2: dict(ses([], ["no_trade_opening_verified"], A=25000), **NOB)}, cell={"class": "complete"})
f.run(A_EXEC, ra(lvl="E0", lifetime_rule="SG-reopen"), "E0: bar 09:35 is the fill reference. G-notrade "
      "under SG-reopen is handled as under F-AX3: expired at 09:36:00.", [],
      {A2: asn([], 1, "99.00", "100.25", "risk", flags=[EXP])},
      orders=[od("open", 1, 200, "09:35", outcome="expired", gap="G-notrade", life="SG-reopen",
                 expiry="09:36:00", date=A2, lvl="E0")])
HD = [("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
      ("10:30", "10:30", "135.10", 1)]
BACK = [("10:59", "10:59", "133.00", 1), ("11:00", "11:00", "132.90", 1), ("11:01", "15:59", "132.80", 1)]
O1030 = {"10:30": dc("135.00", S64, "132.00", "132.00", vw(("132.00", 1000, 59), ("135.00", 1, 1)))}
f.case("B: SG-nextbar, a halt", "Long decided at 10:30:01. A halt runs from 10:30:30 to 10:45:00. Bars "
       "10:31 to 10:44 are missing, G-halt; bar 10:45 exists. From 11:00 on the price is inside the "
       "band.", {T: day(*(HD + [("10:45", "10:58", "134.50", 1)] + BACK))},
       gaps=[[T, "10:31-10:44", "G-halt"]],
       halts=[{"date": T, "start": "10:30:30", "end": "10:45:00"}])
f.run(EXEC, xrun(T, lifetime_rule="SG-nextbar"), "As under F-AX3: sent, no print in its lifetime, no "
      "recorded return, and modelling stops. The open of bar 10:45 is not used.", [],
      {T: bsn([], [XU], status="unpriced", ctx=["fill_reference"])},
      {T: acted(O1030, {"10:30": (0, "open_long", [XU])})},
      orders=[od("open", 1, 757, "10:30", outcome="unobservable", gap="G-halt", life="SG-nextbar",
                 expiry="10:32:00")], cell={"class": "incomplete"})
f.case("B: SG-reopen, a verified no-trade minute", "Bar 10:31 is missing, G-notrade; bar 10:32 opens at "
       "135.30. No halt record. From 11:00 on the price is inside the band.",
       {T: day(*(HD + [("10:32", "10:58", "135.30", 1)] + BACK))}, gaps=[[T, "10:31", "G-notrade"]])
V11 = vw(("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.30", 1, 27), ("133.00", 1, 1))
f.run(EXEC, xrun(T, lifetime_rule="SG-reopen"), "As under F-AX3: expired at 10:32:00, zero return. The "
      "file is flat, so the 11:00 decision (133.00, inside) starts from 0 and does nothing.", [],
      {T: bsn([], [EXP])},
      {T: acted(dict(O1030, **{"11:00": dc("133.00", S64, "132.00", "132.00", V11)}),
                {"10:30": (0, "open_long", [EXP]), "11:00": (0, "none")})},
      orders=[od("open", 1, 757, "10:30", outcome="expired", gap="G-notrade", life="SG-reopen",
                 expiry="10:32:00")], cell={"class": "complete"})
VC = vw(("132.00", 1000, 58), ("135.00", 1, 1))
C1030 = {"10:30": dc("135.00", S64, "132.00", "132.00", VC)}
for cls, life, fl, why in (
        ("G-halt", "SG-nextbar", NOH, "The decision bar is also the fill reference, so the halt is known "
         "(IC-20): the opening order is not sent. SG-nextbar changes nothing."),
        ("G-notrade", "SG-reopen", EXP, "The decision bar is also the fill reference and holds no print: "
         "the order expires. SG-reopen changes nothing; the open of bar 10:45 is not used.")):
    f.case("B paper: decision bar missing, " + cls, "Bar 10:28 closes at 135.00. Bars 10:29 to 10:44 are "
           "missing, %s.%s From 10:45 on the price is 133.00, inside the band."
           % (cls, " A halt runs from 10:29:00 to 10:45:00." if cls == "G-halt" else ""),
           {T: day(("09:30", "10:27", "132.00", 1000), ("10:28", "10:28", "135.00", 1),
                   ("10:45", "15:59", "133.00", 1))}, gaps=[[T, "10:29-10:44", cls]],
           halts=[{"date": T, "start": "10:29:00", "end": "10:45:00"}] if cls == "G-halt" else None)
    for specs, v_ in ((["B0-paper"], False), (PAPER[1:], True)):
        f.run(specs, r_paper(lifetime_rule=life), "The price is carried from bar 10:28: 135.00 above UB = "
              "134.0625, long. " + why + " Zero return.", [], {T: bsn([], [CAR, fl])},
              {T: acted(C1030, {"10:30": (0, "open_long", [CAR, fl])}, v_)}, cell={"class": "complete"})
f.na(NB + CODE, "The file has no order lifetime: it reads the rows present (SPEC 1.3, 4.10).")

# ================================================================ S-4

f = fixture("S-4", "A second-source bar for a minute inside a halt record")
CLS = [("G-halt", True), ("G-notrade", True), ("G-data", False), (None, False)]
for cls, ok in CLS:
    f.acase("A: bar 10:00, " + (cls or "not in the table"), "Long. Bar 10:00 is missing in the primary "
            "source and a halt record covers it, 10:00:00 to 10:01:00. The gap table gives it %s. The "
            "second source, unadjusted and with a convention proof, holds the bar, with a low of 98.00 "
            "below the stop 99.00." % (("as " + cls) if cls else "no entry"),
            {A2: aday(AL, OUT3, omit=["10:00"])}, gaps=[[A2, "10:00", cls]] if cls else None,
            halts=[{"date": A2, "start": "10:00:00", "end": "10:01:00"}],
            second={"adjusted": False, "convention_proof": True, "days": {
                A2: {"bars": {"10:00": ["100.70", "100.70", "98.00", "98.50", 1000]}}}})
    if ok:
        fl = {"G-halt": "carried_through_halt", "G-notrade": "carried_through_notrade"}[cls]
        w = ("The bar is not recovered (IC-64): its low is not read and the stop is not hit. The class "
             "stays %s, so the position is carried to the close." % cls)
        t = ap((1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "100.50", "101.00",
               "0.499", "82.834", flags=[fl])
        f.run(A_PAPER, rp(), w, [t], {A2: asn([t], 1, "99.00", "100.50", "risk")},
              cell={"class": "complete", "recovered": []})
        t = ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99",
               "0.373", "74.6", "s_out", flags=[fl, APX])
        f.run(A_EXEC, ra(), w, [t], {A2: asn([t], 1, "99.00", "100.25", "risk")},
              cell={"class": "complete", "recovered": []})
    else:
        w = ("The bar is not recovered (IC-64) and the class stays as listed: %s. The halt record does not "
             "turn it into a verified gap. The position's state is unknown from 10:00, no return is "
             "recorded and the second source's low is not read." % (cls or "none, which counts as a data "
                                                                     "gap (SPEC 2.5, 2.7)"))
        s_ = dict(flags=[DQ], status="unpriced", ctx=["open_position"])
        f.run(A_PAPER, rp(), w, [a_open((1, 166, "99.00", "100.50"), eb="09:35", lvl="paper")],
              {A2: asn([], 1, "99.00", "100.50", "risk", **s_)},
              cell={"class": "incomplete", "unpriced_own": [A2], "recovered": []})
        f.run(A_EXEC, ra(), w, [a_open((1, 200, "99.00", "100.60"))],
              {A2: asn([], 1, "99.00", "100.25", "risk", **s_)},
              cell={"class": "incomplete", "unpriced_own": [A2], "recovered": []})
    for n in NB:
        t = an(n, (1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "99.0",
               "115.50000000000004", 0.5, 82.834)
        f.run([n], {}, "The notebook reads the table after recovery (IC-09). Nothing is recovered, so the "
              "day has no row for 10:00 and the stop is not hit.", [t], {A1: NB1, A2: nsn([t], 1)})
QUIET = {t_: dc("132.00", S64, "132.00", "132.00", F(132)) for t_ in ("10:00", "10:30", "11:00")}
for cls, ok in CLS:
    f.case("B: decision bar 10:29, " + (cls or "not in the table"), "Every primary bar of the day is at "
           "132.00. Bar 10:29 is missing and a halt record covers it, 10:29:00 to 10:30:00. The gap table "
           "gives it %s. The second source, unadjusted and with a convention proof, has 135.00 for it, "
           "above the band." % (("as " + cls) if cls else "no entry"),
           {T: day(("09:30", "15:59", "132.00", 1000), omit=["10:29"])},
           gaps=[[T, "10:29", cls]] if cls else None,
           halts=[{"date": T, "start": "10:29:00", "end": "10:30:00"}],
           second={"adjusted": False, "convention_proof": True,
                   "days": {T: {"bars": {"10:29": bar("135.00", 1000)}}}})
    for specs, v_ in ((["B0-paper"], False), (PAPER[1:], True), (EXEC, True)):
        run = xrun(T) if specs == EXEC else r_paper()
        if ok:
            f.run(specs, run, "The bar is not recovered (IC-64). The class stays %s, so the price at 10:30 "
                  "is the close of bar 10:28, 132.00: no entry. With 135.00 the file would have opened a "
                  "long." % cls, [], {T: bsn([], [CAR])},
                  {T: acted(QUIET, {"10:00": (0, "none"), "10:30": (0, "none", [CAR]),
                                    "11:00": (0, "none")}, v_)},
                  orders=[] if specs == EXEC else None, cell={"class": "complete", "recovered": []})
        else:
            f.run(specs, run, "The bar is not recovered (IC-64) and stays a data gap: the 10:30 decision "
                  "cannot be evaluated and the session has no recorded return.", [],
                  {T: bsn([], [DQ], status="unpriced", ctx=["decision_bar"])},
                  {T: dict(acted(QUIET, {"10:00": (0, "none")}, v_), **{"10:30": undecided(**COMPLETE)})},
                  orders=[] if specs == EXEC else None,
                  cell={"class": "incomplete", "unpriced_own": [T], "recovered": []})
    for specs, k_, dv in ((CODE[:2], "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm")):
        f.run(specs, {}, "No row 10:29, so no decision is taken there and none of the others acts. The "
              "missing minute is %s. " % ("a verified fact: resolved" if ok else "a data gap: unresolved")
              + N_STD["t" + k_] + ".", [],
              {T: cses([], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv),
                       status="resolved" if ok else "unresolved", labels=[] if ok else [LAB_IN])},
              {T: signals(QUIET, {"10:00": 0, "11:00": 0})}, cell=WH if ok else WI)

# the previous close, the case SPEC 4.8 names
C131 = with_close(STD, d16="131.00")
N131 = counts("132.00", C131, P=757, P2=1525, X2=757, C=758, CP2=1292, CM2=1339)
T26 = day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "135.00", 1),
          ("10:00", "10:00", "135.10", 1), ("10:01", "10:28", "135.20", 1),
          ("10:29", "10:29", "136.00", 1), ("10:30", "10:30", "136.10", 1),
          ("10:31", "15:58", "136.20", 1), ("15:59", "15:59", "137.00", 1))
V26 = {"10:00": vw(H, ("135.00", 1, 1)),
       "10:30": vw(H, ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28), ("136.00", 1, 1))}
D131 = {"10:00": dc("135.00", S64, "132.00", "131.00", V26["10:00"]),
        "10:30": dc("136.00", S64, "132.00", "131.00", V26["10:30"])}
SOON = {"10:00": (0, "open_long"), "10:30": (1, "none")}
SP = (1, "09:59", "135.00", "15:59", "137.00", "scheduled")
SXR = (1, "10:01", "135.20", "15:59", "137.00", "scheduled")
D16S = {"use": "down", "bars": {"15:58": bar("131.00", 1000)}, "omit": ["15:59"]}
SNETS = {"C": "1510.694", "CP2": "2574.956", "CM2": "2668.627"}


def code131(why, status):
    """The four code files with the previous close 131.00, on days 16 and 17."""
    bad = status == "unresolved"
    d16 = {"literal_row": "processed", "literal_input_status": status, "orders": 0, "net": 0,
           "aum": 100000, "labels": [LAB_IN] if bad else [], "flags": LIU if bad else []}
    for specs, k_, dv in ((CODE[:2], "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm")):
        t = bc(SP, N131[k_], SNETS[k_])
        f.run(specs, {}, why + " " + N131["t" + k_] + ".", [t],
              {D[16]: d16, T: cses([t], N131[k_], "132.00", "131.00", dvol=N131[dv] if dv else None,
                                   b2=bool(dv), status=status, labels=[LAB_EQ, LAB_IN] if bad else [])},
              {T: signals(D131, {"10:00": 1, "10:30": 1})}, cell=WI if bad else WH)


PCU = {"pc_status": "undefined", "PC_raw": None, "PC": None}


def lost_pc(why):
    """Paper and -exec files of a session whose previous close is unknown."""
    s_ = dict(bsn([], [DQ], status="unpriced", ctx=["previous_close"]), Oday=F(132), **PCU)
    v_ = dict(s_, vol_window_status="unresolved", sigma_d=None)
    c_ = {"class": "incomplete", "unpriced_own": [T], "recovered": []}
    f.run(PAPER[:2], r_paper(), why, [], {T: s_}, cell=c_)
    f.run(["B2-paper"], r_paper(), why, [], {T: v_}, cell=c_)
    f.run(X1, xrun(T), why, [], {T: s_}, orders=[], cell=c_)
    f.run(X2, xrun(T), why, [], {T: v_}, orders=[], cell=c_)


for cls in ("G-notrade", "G-data"):
    f.case("B: previous close, " + cls, "Bar 15:59 of session 16 is missing and a halt record covers it, "
           "15:59:00 to the close. The gap table gives it as %s. Bar 15:58 closes at 131.00. The second "
           "source, unadjusted and with a convention proof, has 133.50." % cls,
           {D[16]: D16S, T: T26}, gaps=[[D[16], "15:59", cls]],
           halts=[{"date": D[16], "start": "15:59:00", "end": None}],
           second={"adjusted": False, "convention_proof": True,
                   "days": {D[16]: {"bars": {"15:59": bar("133.50", 1000)}}}})
    if cls == "G-notrade":
        w = ("The bar does not contradict the class, because the halt record governs (SPEC 4.8, IC-64): PC "
             "= 131.00, carried, and no session is recovered. UB = 132 x 65/64 = 134.0625, so 135.00 at "
             "10:00 is above: long. With 133.50 the band would be 135.5859 and the entry 10:30. ")
        pc = base("132.00", "131.00", "carried")
        t = bp(SP, 757, "135.001", "136.999", "1.991", "1507.187")
        cl = {"class": "complete", "recovered": []}
        for specs, v_ in ((["B0-paper"], False), (["B1-paper"], True)):
            f.run(specs, r_paper(), w, [t], {T: bsn([t], ["pc_carried"], **pc)}, {T: acted(D131, SOON, v_)},
                  cell=cl)
        t = bp(SP, 1525, "135.001", "136.999", "1.991", "3036.275")
        f.run(["B2-paper"], r_paper(), w + N131["tP2"] + ".", [t],
              {T: bsn([t], ["pc_carried"], **dict(pc, **vol(N131)))}, {T: acted(D131, SOON)}, cell=cl)
        t = bx(SXR, 757, "135.21", "136.99", "1.773", "1342.161")
        f.run(X1, xrun(T), w, [t], {T: bsn([t], ["pc_carried"], **pc)}, {T: acted(D131, SOON)}, cell=cl)
        f.run(X2, xrun(T), w, [t], {T: bsn([t], ["pc_carried"], **dict(pc, **vol(N131)))},
              {T: acted(D131, SOON)}, cell=cl)
        code131("The listing takes the last bar present, 15:58: 131.00. The absence is a verified fact: "
                "resolved.", "resolved")
    else:
        lost_pc("The bar is not recovered (IC-64) and the class stays G-data: PC is unknown and the session "
                "has no recorded return. 133.50 is not used, and 131.00 is not put in its place.")
        code131("The listing takes the last bar present, 15:58: 131.00. The minute is a data gap: "
                "unresolved on both days.", "unresolved")
f.withheld("Code files: how a session with unresolved inputs changes the count of the sessions after it, "
           "outside the reconciliation table (SPEC 4.10 rule 7, case A; F-B12).")

# ================================================================ S-5

f = fixture("S-5", "A close below its own bar's low")
f.case("B: in the decision bar", "Bar 10:29 trades between 134.90 and 135.20 and its close is given as "
       "134.80. That is above UB = 134.0625, so a file that used it would open a long.",
       {T: day(("09:30", "10:28", "132.00", 1000), ("10:30", "10:30", "135.10", 1),
               ("10:31", "15:58", "135.20", 1), ("15:59", "15:59", "136.00", 1),
               bars={"10:29": ["135.00", "135.20", "134.90", "134.80", 1]})})
D5 = {"10:00": QUIET["10:00"],
      "10:30": dc("134.80", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 59), (tp3("135.20", "134.90", "134.80"), 1, 1)))}
W5 = ("A close outside its own range is invalid in Strategy B: the bar counts as missing with G-data "
      "(IC-07). The 10:30 decision cannot be evaluated; no return is recorded.")
for specs, v_ in ((["B0-paper"], False), (PAPER[1:], True), (EXEC, True)):
    f.run(specs, xrun(T) if specs == EXEC else r_paper(), W5, [],
          {T: bsn([], [DQ], status="unpriced", ctx=["decision_bar"])},
          {T: dict(acted(D5, {"10:00": (0, "none")}, v_), **{"10:30": undecided(**COMPLETE)})},
          orders=[] if specs == EXEC else None, cell={"class": "incomplete", "unpriced_own": [T]})
ROW5 = (1, "10:29", "134.80", "15:59", "136.00", "scheduled")
for specs, k_, dv, nt in ((CODE[:2], "C", None, "904.294"), ([CODE[2]], "CP2", "sp", "1541.356"),
                          ([CODE[3]], "CM2", "sm", "1559.251")):
    t = bc(ROW5, N_STD[k_], nt)
    f.run(specs, {}, "The listing uses the close as it stands, 134.80, and opens a long. The price is "
          "invalid, so the day is unresolved (IC-41). " + N_STD["t" + k_] + ".", [t],
          {T: cses([t], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv),
                   status="unresolved", labels=[LAB_IN])},
          {T: signals(D5, {"10:00": 0, "10:30": 1})}, cell=WI)
LH = [("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
      ("10:30", "10:30", "135.10", 1), ("10:31", "15:58", "135.20", 1), ("15:59", "15:59", "136.00", 1)]
f.case("B: in a window bar", "Bar 10:29 of session 10 trades between 127.00 and 128.00 and its close is "
       "given as 126.00. Taken as it stands, its move is 2/128, like the other thirteen.",
       {D[10]: {"use": "down", "bars": {"10:29": ["128.00", "128.00", "127.00", "126.00", 1000],
                                        "15:59": bar(STD[9], 1000)}}, T: day(*LH)})
W5 = ("The observation of session 10 at 10:29 is unknown (SPEC 4.5, row 5), and it lies inside the 14 "
      "sessions, so the window at 10:30 is unresolved. The 10:00 window is complete. No return is "
      "recorded.")
UW = undecided(band_window_status="unresolved", window_dates=None, passed_over=None)
for specs, v_ in ((["B0-paper"], False), (PAPER[1:], True), (EXEC, True)):
    f.run(specs, xrun(T) if specs == EXEC else r_paper(), W5, [],
          {T: bsn([], [DQ], status="unpriced", ctx=["band_window"])},
          {T: dict(acted(QUIET, {"10:00": (0, "none")}, v_), **{"10:30": UW})},
          orders=[] if specs == EXEC else None, cell={"class": "incomplete", "unpriced_own": [T]})
LP = (1, "10:29", "135.00", "15:59", "136.00", "scheduled")
for specs, k_, dv, nt in ((CODE[:2], "C", None, "752.694"), ([CODE[2]], "CP2", "sp", "1282.956"),
                          ([CODE[3]], "CM2", "sm", "1297.851")):
    t = bc(LP, N_STD[k_], nt)
    un = {"literal_row": "processed", "literal_input_status": "unresolved", "orders": 0, "net": 0,
          "flags": LIU}
    f.run(specs, {}, "The listing averages the move as it stands: 1/64, and trades. Session 10 itself is "
          "unresolved (skipped by the listing), and so is every later processed day, whose window holds "
          "the price. " + N_STD["t" + k_] + ".", [t],
          {D[9]: {"literal_row": "skipped", "literal_input_status": "resolved", "flags": []},
           D[10]: {"literal_row": "skipped", "literal_input_status": "unresolved", "flags": LIU},
           D[15]: dict(un, labels=[LAB_IN]), D[16]: dict(un, labels=[LAB_EQ, LAB_IN]),
           T: cses([t], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv),
                   status="unresolved", labels=[LAB_EQ, LAB_IN])},
          {T: signals(O1030, {"10:30": 1})}, cell=WI)
f.case("B: in the last bar of the previous session", "Bar 15:59 of session 16 trades between 131.50 and "
       "132.50 and its close is given as 131.00. Bar 15:58 closes at 130.00.",
       {D[16]: {"use": "down", "bars": {"15:58": bar("130.00", 1000),
                                        "15:59": ["132.00", "132.50", "131.50", "131.00", 1000]}},
        T: T26}, closes=C131)
lost_pc("An invalid close is unknown (SPEC 4.8, case 4). It is not repaired, and neither the bar's low nor "
        "the 15:58 close is put in its place. No return is recorded.")
code131("The listing uses the close as it stands: PC = 131.00, long at 10:00. The price is invalid: day 16 "
        "(its own bar) and day 17 are unresolved.", "unresolved")
f.acase("A: in the decision bar", "Bar 09:34 trades between 99.40 and 100.00 and its close is given as "
        "99.10. The highest high of the range is 101.00.",
        {A2: aday(dict(AS, **{"09:34": ["100.00", "100.00", "99.40", "99.10", 1000]}),
                  [("09:35", "09:35", "99.05"), ("09:36", "09:36", "98.90"), ("09:37", "15:58", "98.80"),
                   ("15:59", "15:59", "98.00")])})
W5 = "Strategy A uses the close as delivered (IC-07): direction -1, stop 101.00. "
t = ap((-1, 128, "101.00", "99.05", "15:59", "98.00", "scheduled", None), "99.05", "98.00", "1.049",
       "134.272")
f.run(A_PAPER, rp(), W5 + "R = 1.95, 128 = floor(250/1.95 = 128.21).", [t],
      {A2: asn([t], -1, "101.00", "99.05", "risk")}, cell={"class": "complete"})
t = ax((-1, 131, "101.00", "98.90", "15:59", "98.00", "scheduled", None), "98.89", "98.01", "0.873",
       "114.363", "s_out", flags=[APX])
f.run(A_EXEC, ra(), W5 + "P_ref = 99.10, the close itself: R_plan = 1.90, 131 = floor(250/1.90 = "
      "131.58).", [t], {A2: asn([t], -1, "101.00", "99.10", "risk")}, cell={"class": "complete"})
for n in NB:
    t = an(n, (-1, 128, "101.00", "99.05", "15:59", "98.00", "scheduled", None),
           "101.00000000000001", "79.5499999999999", 1.05, 134.272)
    f.run([n], {}, "The notebook has no test on prices. " + W5 + "128 = floor(128.21).", [t],
          {A1: NB1, A2: nsn([t], -1)})
f.acase("A: in the last bar", "Long. Bar 15:59 trades between 100.80 and 101.10 and its close is given as "
        "100.40.", {A2: aday(AL, OUT3[:3], {"15:59": ("100.90", "101.10", "100.80", "100.40")})})
W5 = "Strategy A uses the close as delivered (IC-07): the exit price is 100.40. "
t = ap((1, 166, "99.00", "100.50", "15:59", "100.40", "scheduled", None), "100.50", "100.40", "-0.101",
       "-16.766")
f.run(A_PAPER, rp(), W5, [t], {A2: asn([t], 1, "99.00", "100.50", "risk")}, cell={"class": "complete"})
t = ax((1, 200, "99.00", "100.60", "15:59", "100.40", "scheduled", None), "100.61", "100.39", "-0.227",
       "-45.4", "s_out", flags=[APX])
f.run(A_EXEC, ra(), W5, [t], {A2: asn([t], 1, "99.00", "100.25", "risk")}, cell={"class": "complete"})
for n in NB:
    t = an(n, (1, 166, "99.00", "100.50", "15:59", "100.40", "scheduled", None), "99.0",
           "115.50000000000004", -0.1, -16.766)
    f.run([n], {}, "The last row's close as delivered, 100.40.", [t], {A1: NB1, A2: nsn([t], 1)})
f.withheld("Code files: how a session with unresolved inputs changes the count of the sessions after it, "
           "outside the reconciliation table (SPEC 4.10 rule 7, case A; F-B12).")

# ================================================================ S-6

f = fixture("S-6", "A halt that ends, or becomes known, exactly at the decision")
T6 = ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99", "0.373",
        "74.6", "s_out", flags=[APX])


def s6a(dl, sent, why):
    if sent:
        f.run(A_EXEC, ra(dl=dl), why + " The order is sent.", [T6],
              {A2: asn([T6], 1, "99.00", "100.25", "risk")},
              orders=[od("open", 1, 200, "09:35", ("09:36", "100.60"), date=A2, dl=dl)])
    else:
        f.run(A_EXEC, ra(dl=dl), why + " No order is sent: no_order_halt, zero return. Bar 09:36 exists "
              "and is not used.", [], {A2: asn([], 1, "99.00", "100.25", None, flags=[NOH])}, orders=[],
              cell={"class": "complete"})


f.acase("A: decision at the resumption", "A halt from 09:34:30 to 09:35:01. Every bar exists. The two runs "
        "differ only in the declared feed delay.", {A2: aday(AL, OUT3)},
        halts=[{"date": A2, "start": "09:34:30", "end": "09:35:01"}])
s6a(("1", "0", "1", "1"), True, "decision_ts = 09:35:01, the recorded resumption. The halt is in force "
    "only while decision_ts < resumption (IC-17), so it no longer is.")
s6a(("0.999", "0", "1", "1"), False, "decision_ts = 09:35:00.999, one thousandth of a second before the "
    "resumption: the notice (09:34:30.999) has arrived and the halt is in force.")
f.acase("A: decision at the notice", "A halt from 09:35:01 to 09:35:40. Every bar exists. The feed delay is "
        "1 s, so the notice arrives at 09:35:02. The first two runs differ only in the waiting time.",
        {A2: aday(AL, OUT3)}, halts=[{"date": A2, "start": "09:35:01", "end": "09:35:40"}])
s6a(("1", "1", "1", "1"), False, "decision_ts = 09:35:02 = start + feed delay: the notice counts as "
    "arrived (start + feed <= decision_ts) and the halt is in force.")
s6a(("1", "0.999", "1", "1"), True, "decision_ts = 09:35:01.999, one thousandth of a second before the "
    "notice. The halt is in force and not yet known.")
t = ax((1, 200, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "100.51", "100.99", "0.473",
       "94.6", "s_out", flags=[APX], eb="09:35", lvl="E0")
f.run(A_EXEC, ra(lvl="E0", dl=("1", "1", "1", "1")), "E0: all four delays count as zero, so decision_ts = "
      "09:35:00, before the halt starts. The order is sent and filled at the open of bar 09:35.", [t],
      {A2: asn([t], 1, "99.00", "100.25", "risk")},
      orders=[od("open", 1, 200, "09:35", ("09:35", "100.50"), date=A2, lvl="E0")])
D6 = {"10:30": O1030["10:30"],
      "11:00": dc("133.00", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28),
                     ("133.00", 1, 1)))}
f.case("B: decision at the resumption", "A halt from 10:29:30 to 10:30:01. Every bar exists. Long at 10:30 "
       "if the order is sent; at 11:00 the price is 133.00, inside the band and below the long stop. The "
       "two runs differ only in the declared feed delay.",
       {T: day(*(HD + [("10:31", "10:58", "135.20", 1)] + BACK))},
       halts=[{"date": T, "start": "10:29:30", "end": "10:30:01"}])
t = bx((1, "10:31", "135.20", "11:01", "132.80", "signal"), 757, "135.21", "132.79", "-2.427",
       "-1837.239")
f.run(EXEC, xrun(T), "decision_ts = 10:30:01, the recorded resumption: the halt is no longer in force and "
      "the order is sent (IC-17).", [t], {T: bsn([t])},
      {T: acted(D6, {"10:30": (0, "open_long"), "11:00": (1, "close")})},
      orders=[od("open", 1, 757, "10:30", ("10:31", "135.20")),
              od("close", 1, 757, "11:00", ("11:01", "132.80"))])
f.run(EXEC, xrun(T, dl=("0.999", "0", "1", "1")), "decision_ts = 10:30:00.999, one thousandth of a second "
      "before the resumption: known and in force. No order is sent. The file is flat at 11:00.", [],
      {T: bsn([], [NOH])}, {T: acted(D6, {"10:30": (0, "open_long", [NOH]), "11:00": (0, "none")})},
      orders=[], cell={"class": "complete"})
f.case("B: decision at the notice", "A halt from 10:30:01 to 10:45:00. Bars 10:31 to 10:44 are missing, "
       "G-halt. The feed delay is 1 s, so the notice arrives at 10:30:02. The two runs differ only in the "
       "waiting time.", {T: day(*(HD + [("10:45", "10:58", "134.50", 1)] + BACK))},
       gaps=[[T, "10:31-10:44", "G-halt"]],
       halts=[{"date": T, "start": "10:30:01", "end": "10:45:00"}])
D6["11:00"] = dc("133.00", S64, "132.00", "132.00",
                 vw(("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("134.50", 1, 14),
                    ("133.00", 1, 1)))
f.run(EXEC, xrun(T, dl=("1", "1", "1", "1")), "decision_ts = 10:30:02 = start + feed delay: known and in "
      "force. No order is sent, zero return.", [], {T: bsn([], [NOH])},
      {T: acted(D6, {"10:30": (0, "open_long", [NOH]), "11:00": (0, "none")})}, orders=[],
      cell={"class": "complete"})
f.run(EXEC, xrun(T, dl=("1", "0.999", "1", "1")), "decision_ts = 10:30:01.999, one thousandth of a second "
      "before the notice: not known, so the order is sent. No print exists in its lifetime: "
      "execution_unobservable, no recorded return.", [],
      {T: bsn([], [XU], status="unpriced", ctx=["fill_reference"])},
      {T: acted(D6, {"10:30": (0, "open_long", [XU])})},
      orders=[od("open", 1, 757, "10:30", outcome="unobservable", gap="G-halt",
                 dl=("1", "0.999", "1", "1"))], cell={"class": "incomplete"})
f.na(A_PAPER + NB + PAPER + CODE, "The file has no declared delays and no halt test at decision_ts; a "
     "paper file meets a halt only where a bar is missing (SPEC 2.6, 2.7, IC-20).")

# ================================================================ S-7

f = fixture("S-7", "A cell whose equity rises, falls and rises again")
FIVE = ("total_return", "mean_ret", "ann_vol", "sharpe", "max_drawdown")


def cell5(lits, rets, equity):
    """The five stated figures against plain arithmetic on the stated returns. equity is the
    stated curve, starting at 1: products of 1 + ret, or one plus the running sum."""
    n = len(rets)
    m = sum(rets) / n
    sd = dec_(sum((x - m) ** 2 for x in rets) / (n - 1)).sqrt()
    y = Decimal(252).sqrt()
    # the stated peak is the curve after session 1, the stated trough the lowest point after it
    peak, trough = equity[1], min(equity[2:])
    assert peak == max(equity) and trough > equity[0]
    for v, x in zip(lits, (equity[-1] - 1, m, sd * y, dec_(m) / sd * y, (peak - trough) / peak)):
        assert abs(float(x) - v) < 1e-13 * max(1, abs(v)), (v, float(x))
    return {"class": "complete", "n_sessions": n, "n_priced": n, "n_unpriced": 0, "n_warmup": 0,
            "unpriced_own": [], "unpriced_equity_only": [], "equity_unknown_from": None,
            "headline": dict(zip(FIVE, lits)), "descriptive": None, "or_low": None, "or_high": None}


def curve(steps, start):
    """The stated equity after each session, over the start."""
    return [F(1)] + [F(x) / start for x in steps]


STOPL = {"11:00": ("100.70", "100.70", "98.80", "99.40")}
STOPS = {"11:00": ("99.30", "101.20", "99.30", "100.60")}
f.acase("A: five sessions", "Session 1 gains, 2 and 3 are stopped out (long, then short), 4 is flat and "
        "does not trade, 5 gains less than was lost. The running peak is the equity after session 1: above "
        "the start, and not reached again.",
        {A1: aday(AL, [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60"),
                       ("09:37", "10:59", "102.00"), ("11:00", "15:58", "106.00"),
                       ("15:59", "15:59", "107.00")]),
         A2: aday(AL, OUT3, STOPL),
         A3: aday(AS, [("09:35", "09:35", "99.50"), ("09:36", "09:36", "99.40"),
                       ("09:37", "15:59", "99.30")], STOPS),
         A5: aday(AL, [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60"),
                       ("09:37", "15:58", "102.00"), ("15:59", "15:59", "103.00")])}, cal=5)


def series_a(specs, run, why, mk, ns, nets, eq, fre, prefs, lits):
    """ns: stated share counts; nets: stated results; eq: stated equity after each session."""
    A = [25000] * 5 if fre else [25000] + [F(x) for x in eq[:4]]
    dates, sides = (A1, A2, A3, None, A5), (1, 1, -1, None, 1)
    stops = ("99.00", "99.00", "101.00", None, "99.00")
    tr, ss, rets, k = [], {}, [], 0
    for i, d in enumerate((A1, A2, A3, A4, A5)):
        if dates[i] is None:
            ss[d] = dict(ses([], A=A[i]), direction=0)
            rets.append(F(0))
            continue
        t = mk(i, ns[k], nets[k], A[i], d)
        plan = abs(F(prefs[i]) - F(stops[i]))
        is_floor(ns[k], F(A[i]) / 100, 1, plan)
        assert F(ns[k] + 1) * F(prefs[i]) < A[i] * (1 if t["entry_bar"] == "09:36" else 4)
        tr.append(t)
        ss[d] = asn([t], sides[i], stops[i], prefs[i], "risk", A=A[i])
        rets.append(F(nets[k]) / F(A[i]))
        k += 1
    f.run(specs, run, why, tr, ss, cell=cell5(lits, rets, curve(eq, 25000)))


PXP = [("15:59", "107.00", "scheduled", None, "100.50", "107.00", "6.499"),
       ("11:00", "99.00", "stop", LVL, "100.50", "99.00", "-1.501"),
       ("11:00", "101.00", "stop", LVL, "99.50", "101.00", "-1.501"), None,
       ("15:59", "103.00", "scheduled", None, "100.50", "103.00", "2.499")]
PXX = [("15:59", "107.00", "scheduled", None, "100.60", "100.61", "106.99", "6.373", "s_out"),
       ("11:00", "99.00", "stop", LVL, "100.60", "100.61", "98.99", "-1.627", "s_stop"),
       ("11:00", "101.00", "stop", LVL, "99.40", "99.39", "101.01", "-1.627", "s_stop"), None,
       ("15:59", "103.00", "scheduled", None, "100.60", "100.61", "102.99", "2.373", "s_out")]
SD, ST = (1, 1, -1, None, 1), ("99.00", "99.00", "101.00", None, "99.00")


def mkp(i, n, net, A, d):
    xb, xr, xt, sxr, ep, xp, rps = PXP[i]
    return ap((SD[i], n, ST[i], ep, xb, xr, xt, sxr), ep, xp, rps, net, date=d, A=A)


def mkx(i, n, net, A, d):
    xb, xr, xt, sxr, er, ep, xp, rps, leg = PXX[i]
    return ax((SD[i], n, ST[i], er, xb, xr, xt, sxr), ep, xp, rps, net, leg, date=d, A=A,
              flags=[APX] if xt == "scheduled" else [])


WC = ("Each session is sized from the equity the one before wrote. The largest fall runs from the equity "
      "after session 1 to that after session 3 and is divided by the first of the two, not by 25,000. The "
      "flat session is a zero in the series: five returns, divisor 4. ")
WF = ("fre: every session is sized from A_ref = 25,000 and its return is the result over 25,000. The total "
      "is the sum of the returns; the drawdown is measured on one plus the running sum. ")
PP, PX = ("100.50", "100.50", "99.50", None, "100.50"), ("100.25", "100.25", "99.75", None, "100.25")
series_a(A_PAPER, rp(A1), WC + "Drawdown (26078.834 - 25560.989)/26078.834.", mkp, (166, 173, 172, 170),
         ("1078.834", "-259.673", "-258.172", "424.83"),
         ("26078.834", "25819.161", "25560.989", "25560.989", "25985.819"), False, PP,
         (0.03943276, 0.007963427291365647, 0.35677895171036367, 5.624725527679861,
          0.019856907712975203))
series_a(A_PAPER, rp(A1, equity_rule="fre"), WF + "Drawdown 498.332/26078.834.", mkp, (166,) * 4,
         ("1078.834", "-249.166", "-249.166", "414.834"),
         ("26078.834", "25829.668", "25580.502", "25580.502", "25995.336"), True, PP,
         (0.03981344, 0.007962688, 0.3566643628323355, 5.626010291763527, 0.019108676407848604))
series_a(A_EXEC, ra(first=A1), "E1, S1, M-1x. " + WC + "Drawdown (26274.6 - 25596.141)/26274.6.", mkx,
         (200, 210, 207, 204), ("1274.6", "-341.67", "-336.789", "484.092"),
         ("26274.6", "25932.93", "25596.141", "25596.141", "26080.233"), False, PX,
         (0.04320932, 0.008781191355040841, 0.42811689467132885, 5.168822461839856,
          0.02582185837272499))
series_a(A_EXEC, ra(first=A1, equity_rule="fre"), "E1, S1, M-1x. " + WF + "Drawdown 650.8/26274.6.", mkx,
         (200,) * 4, ("1274.6", "-325.4", "-325.4", "474.6"),
         ("26274.6", "25949.2", "25623.8", "25623.8", "26098.4"), True, PX,
         (0.043936, 0.0087872, 0.4283557774822233, 5.169474806702931, 0.024769168702853707))

B7D = [day(("09:30", "10:28", o, 1000), ("10:29", "10:29", a, 1), ("10:30", "10:30", b_, 1),
           ("10:31", "15:58", c_, 1), ("15:59", "15:59", z, 1))
       for o, a, b_, c_, z in (("132.00", "135.00", "135.10", "135.20", "139.00"),
                               ("139.00", "142.50", "142.60", "142.70", "140.00"),
                               ("140.00", "136.50", "136.40", "136.30", "134.00"))]
f.case("B: three sessions", "Sessions %s to %s. A long that gains, a long that loses at the close and a "
       "short that gains less than was lost. Each opens at the close before it, and the average move stays "
       "between 1/64 and 0.0171, far inside each entry." % (D[17], D[19]),
       {D[17]: B7D[0], D[18]: B7D[1], D[19]: B7D[2]}, cal=19)
SD7 = [b1.stdev((STD + ["139.00", "140.00"])[k - 16:k - 1], 13) for k in (17, 18, 19)]
assert [round(float(x), 10) for x in SD7] == [0.0103591982, 0.0170369153, 0.0169705753]
ACT7 = {D[17]: {"10:30": {"position_before": 0, "action": "open_long"}},
        D[18]: {"10:30": {"position_before": 0, "action": "open_long"}},
        D[19]: {"10:30": {"position_before": 0, "action": "open_short"}}}
ROWP = [((1, "10:29", "135.00", "15:59", "139.00", "scheduled"), "135.001", "138.999", "3.991"),
        ((1, "10:29", "142.50", "15:59", "140.00", "scheduled"), "142.501", "139.999", "-2.509"),
        ((-1, "10:29", "136.50", "15:59", "134.00", "scheduled"), "136.499", "134.001", "2.491")]
ROWX = [((1, "10:31", "135.20", "15:59", "139.00", "scheduled"), "135.21", "138.99", "3.773"),
        ((1, "10:31", "142.70", "15:59", "140.00", "scheduled"), "142.71", "139.99", "-2.727"),
        ((-1, "10:31", "136.30", "15:59", "134.00", "scheduled"), "136.29", "134.01", "2.273")]


def series_b(specs, run, why, rows, mk, ns, nets, eq, fre, lits, lev=None, sd=False):
    A = [100000] * 3 if fre else [100000] + [F(x) for x in eq[:2]]
    tr, ss, rets = [], {}, []
    for i, (row, ep, xp, rps) in enumerate(rows):
        d, o = D[17 + i], ("132.00", "139.00", "140.00")[i]
        is_floor(ns[i], A[i], F(min(Decimal(lev), Decimal("0.02") / SD7[i])) if lev else 1, o)
        t = mk(row, ns[i], ep, xp, rps, nets[i], date=d)
        tr.append(t)
        ss[d] = bsn([t], A=A[i], Oday=F(o), PC=F(("132.00", "139.00", "140.00")[i]),
                    **({"vol_window_status": "complete", "sigma_d": SD7[i]} if sd else {}))
        rets.append(F(nets[i]) / F(A[i]))
    f.run(specs, run, why, tr, ss, ACT7, cell=cell5(lits, rets, curve(eq, 100000)))


WC = ("Each session is sized from the equity the one before wrote. The fall of session 2 is divided by the "
      "peak after session 1. ")
WF = "fre: sizes from A_ref = 100,000; returns over 100,000; total and drawdown on their running sum. "
SDT = "0.02/sd = 1.93065, 1.17392, 1.17851. "
series_b(PAPER[:2], r_paper(), WC, ROWP, bp, (757, 741, 722), ("3021.187", "-1859.169", "1798.502"),
         ("103021.187", "101162.018", "102960.52"), False,
         (0.0296052, 0.009981276367506954, 0.39775499060421715, 6.323696003891407, 0.01804647232418318))
series_b(PAPER[:2], r_paper(equity_rule="fre"), WF, ROWP, bp, (757, 719, 714),
         ("3021.187", "-1803.971", "1778.574"), ("103021.187", "101217.216", "102995.79"), True,
         (0.0299579, 0.009985966666666667, 0.3977130057880728, 6.327335448871226, 0.017510679623600145))
series_b(["B2-paper"], r_paper(), WC + SDT, ROWP, bp, (1462, 893, 872),
         ("5834.842", "-2240.537", "2172.152"), ("105834.842", "103594.305", "105766.457"), False,
         (0.05766457, 0.019382054736210262, 0.6315353134723922, 7.73397415683629, 0.021170126563802117),
         lev=4, sd=True)
series_b(["B2-paper"], r_paper(equity_rule="fre"), WF + SDT, ROWP, bp, (1462, 844, 841),
         ("5834.842", "-2117.596", "2094.931"), ("105834.842", "103717.246", "105812.177"), True,
         (0.05812177, 0.019373923333333334, 0.6315766543037153, 7.7302234760124815, 0.020008495878890243),
         lev=4, sd=True)
for sp_, sd_ in ((X1, False), (X2, True)):
    w = "E1, S1, M-1x. " + ("" if not sd_ else "0.02/sd is above 1 on each day, so cap_d = 1.00 binds. ")
    series_b(sp_, xrun(T), w + WC, ROWX, bx, (757, 739, 720), ("2856.161", "-2015.253", "1636.56"),
             ("102856.161", "100840.908", "102477.468"), False,
             (0.02477468, 0.008399271144607742, 0.3970832251160837, 5.330409834921578,
              0.019592924530792085), lev=1 if sd_ else None, sd=sd_)
    series_b(sp_, xrun(T, equity_rule="fre"), w + WF, ROWX, bx, (757, 719, 714),
             ("2856.161", "-1960.713", "1622.922"), ("102856.161", "100895.448", "102518.37"), True,
             (0.0251837, 0.008394566666666667, 0.39720963253694186, 5.325728851259058,
              0.01906266946906564), lev=1 if sd_ else None, sd=sd_)
f.na(NB, "The cell of a notebook file is null (INTERFACE 3.5).")
f.na(CODE, "The cell of a code file holds no figure (F-B12), and the file has no equity_rule.")

# ================================================================ S-8

f = fixture("S-8", "The risk term and the cap term are equal")
CB = "cap_bound"


def s8(name, note, five, o35, o36, last):
    f.acase(name, note, {A2: aday(five, [("09:35", "09:35", o35), ("09:36", "15:58", o36),
                                         ("15:59", "15:59", last)])})


def s8x(specs, margin, side, n, stop, pref, o36, last, lits, rule, why):
    t = ax((side, n, stop, o36, "15:59", last, "scheduled", None), *lits, leg="s_out",
           flags=[APX] + ([CB] if rule == "cap" else []))
    f.run(specs, ra(margin=margin), "%s, E1, S1. " % margin + why, [t],
          {A2: asn([t], side, stop, pref, rule)})


def s8p(side, n, stop, e, last, lits, rule, why):
    t = ap((side, n, stop, e, "15:59", last, "scheduled", None), *lits,
           flags=[CB] if rule == "cap" else [])
    f.run(A_PAPER, rp(), why, [t], {A2: asn([t], side, stop, e, rule)})


EQ = " The terms are equal: the cap is not strictly smaller, so no cap_bound, and risk sets the size."
s8("long, 0.25 of risk at 100.00", "C[09:34] and O[09:35] are both 100.00; the stop is 99.75.",
   rng("99.80", "100.10", "99.75", "100.00"), "100.00", "100.10", "100.50")
s8p(1, 1000, "99.75", "100.00", "100.50", ("100.00", "100.50", "0.499", "499"), "risk",
    "250/0.25 = 1000 and 4 x 25000/100 = 1000." + EQ)
s8x(["A1-exec"], "M-maint-ref", 1, 1000, "99.75", "100.00", "100.10", "100.50",
    ("100.11", "100.49", "0.373", "373"), "risk", "250/0.25 = 1000 and 4.00 x 25000/100 = 1000." + EQ)
s8("long, 0.24 of risk at 100.00", "The same day with the stop at 99.76, one cent nearer.",
   rng("99.80", "100.10", "99.76", "100.00"), "100.00", "100.10", "100.50")
s8p(1, 1000, "99.76", "100.00", "100.50", ("100.00", "100.50", "0.499", "499"), "cap",
    "250/0.24 = 1041.67 against 1000: the cap term is smaller. The count is again 1000; only the rule "
    "that set it differs.")
s8x(["A1-exec"], "M-maint-ref", 1, 1000, "99.76", "100.00", "100.10", "100.50",
    ("100.11", "100.49", "0.373", "373"), "cap", "250/0.24 = 1041.67 against 1000: the cap binds.")
s8("short, 0.25 of risk at 100.00", "Mirrored: the stop is 100.25.",
   rng("100.20", "100.25", "99.90", "100.00"), "100.00", "99.90", "99.50")
s8p(-1, 1000, "100.25", "100.00", "99.50", ("100.00", "99.50", "0.499", "499"), "risk",
    "250/0.25 = 1000 and 4 x 25000/100 = 1000." + EQ)
for nm, five, side, stop, o36, last, lits, rule, w in (
        ("long, 1.00 of risk at 100.00", rng("99.50", "100.20", "99.00", "100.00"), 1, "99.00", "100.10",
         "100.50", ("100.11", "100.49", "0.373", "93.25"), "risk", "250/1.00 = 250 and 25000/100 = 250."
         + EQ),
        ("long, 0.99 of risk at 100.00", rng("99.50", "100.20", "99.01", "100.00"), 1, "99.01", "100.10",
         "100.50", ("100.11", "100.49", "0.373", "93.25"), "cap", "250/0.99 = 252.53 against 250: the "
         "cap binds, at the same count."),
        ("short, 1.00 of risk at 100.00", rng("100.50", "101.00", "99.80", "100.00"), -1, "101.00", "99.90",
         "99.50", ("99.89", "99.51", "0.373", "93.25"), "risk", "250/1.00 = 250 and 25000/100 = 250."
         + EQ)):
    s8(nm, "C[09:34] is 100.00; the stop is %s." % stop, five, "100.00", o36, last)
    s8x(A_EXEC, "M-1x", side, 250, stop, "100.00", o36, last, lits, rule, w)
for sid, nm, five, side, n, stop, pref, o36, last, lits, w in (
        ("A1-exec", "short at the 3.33 cap", rng("100.00", "100.20", "99.80", "99.90"), -1, 833, "100.20",
         "99.90", "99.80", "99.40", ("99.79", "99.41", "0.373", "310.709"),
         "250/0.30 = 833.33 and 3.33 x 25000/99.90 = 83250/99.90 = 833.33, the same fraction 2500/3."),
        ("A2-exec", "long at the 1.33 cap", rng("132.50", "133.10", "132.00", "133.00"), 1, 250, "132.00",
         "133.00", "133.20", "134.00", ("133.21", "133.99", "0.773", "193.25"),
         "250/1.00 = 250 and 1.33 x 25000/133 = 250."),
        ("A2-exec", "short at the 1.11 cap", rng("111.50", "112.00", "110.90", "111.00"), -1, 250,
         "112.00", "111.00", "110.80", "110.00", ("110.79", "110.01", "0.773", "193.25"),
         "250/1.00 = 250 and 1.11 x 25000/111 = 250.")):
    s8(nm, "C[09:34] is %s; the stop is %s." % (pref, stop), five, pref, o36, last)
    s8x([sid], "M-maint-ref", side, n, stop, pref, o36, last, lits, "risk", w + EQ)
f.na(NB, "A notebook file reports neither size_rule nor cap_bound (INTERFACE 3.1, IC-30).")
f.na(ALL_B, "Strategy B has no risk term (SPEC 4.3).")

# ================================================================ S-9

f = fixture("S-9", "Code files: which unresolved day makes the cell incomplete")
SG9 = {"10:00": 0, "10:30": 1}
for nm, note, days, gp, st5, stT, w in (
        ("the unresolved day is skipped", "Bar 09:45 of session 5 is missing, G-data. The listing skips "
         "sessions 2 to 14. Bar 09:45 is no decision bar, no opening bar and no last bar, so no later "
         "session reads it.", {D[5]: {"use": "up", "bars": {"15:59": bar(STD[4], 1000)}, "omit": ["09:45"]},
                               T: day(*LH)}, [[D[5], "09:45", "G-data"]], "unresolved", "resolved",
         "Session 5 is unresolved and skipped; sessions 15, 16 and 17 are processed and resolved. The class "
         "is null: how a skipped day counts is F-B12 (IC-88). "),
        ("the unresolved day is processed", "Bar 09:45 of session 17 is missing, G-data. The listing "
         "processes that day.", {T: day(*LH, omit=["09:45"])}, [[T, "09:45", "G-data"]], "resolved",
         "unresolved", "Session 17 is processed and unresolved; every other session is resolved. The class "
         "is incomplete (IC-88). The literal figure does not change. ")):
    f.case(nm, note, days, gaps=gp)
    bad = stT == "unresolved"
    v0 = vw(("132.00", 1000, 58 if bad else 59), ("135.00", 1, 1))
    ds = {"10:00": QUIET["10:00"], "10:30": dc("135.00", S64, "132.00", "132.00", v0)}
    for specs, k_, dv, nt in ((CODE[:2], "C", None, "752.694"), ([CODE[2]], "CP2", "sp", "1282.956"),
                              ([CODE[3]], "CM2", "sm", "1297.851")):
        t = bc(LP, N_STD[k_], nt)
        ok = {"literal_row": "processed", "literal_input_status": "resolved", "orders": 0, "net": 0,
              "labels": [], "flags": []}
        f.run(specs, {}, w + N_STD["t" + k_] + ".", [t],
              {D[1]: {"literal_row": "not_in_loop", "literal_input_status": None},
               D[5]: {"literal_row": "skipped", "literal_input_status": st5, "ret": None, "aum": 100000,
                      "labels": [], "flags": LIU if not bad else []},
               D[14]: {"literal_row": "skipped", "literal_input_status": "resolved", "flags": []},
               D[15]: ok, D[16]: ok,
               T: cses([t], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv),
                       status=stT, labels=[LAB_IN] if bad else [])},
              {T: signals(ds, SG9)}, cell=WI if bad else WH)
f.na(ALL_A + PAPER + EXEC, "The row is about the four Strategy B code files.")
f.withheld("How the skipped session 5 counts outside the reconciliation table (SPEC 4.10 rule 7, case B; "
           "F-B12).")

# ================================================================ S-10

f = fixture("S-10", "No bar after the entry's own: the exit is priced in the entry bar")
CN = "carried_through_notrade"
W10 = ("SPEC 2.6: the scheduled exit is the close of the latest existing bar, a conditional scenario with "
       "scheduled_exit_carried and not scheduled_exit_approx (IC-83, as built). ")
B35 = ("100.50", "100.90", "100.20", "100.80")
f.acase("A: nothing after bar 09:35", "Long. Bars 09:36 to 15:59 are missing, every one G-notrade. Bar "
        "09:35 opens at 100.50 and closes at 100.80.", {A2: aday(AL, [], {"09:35": B35})},
        gaps=[[A2, "09:36-15:59", "G-notrade"]])
t = ap((1, 166, "99.00", "100.50", "09:35", "100.80", "scheduled", None), "100.50", "100.80", "0.299",
       "49.634", flags=[CN, SC], xc=CBS)
f.run(A_PAPER, rp(), W10 + "Entry and exit are the open and the close of bar 09:35. Minutes 09:36 to 15:58 "
      "pass with the position open: carried_through_notrade; the last minute belongs to the scheduled-exit "
      "table alone (IC-27).", [t], {A2: asn([t], 1, "99.00", "100.50", "risk")}, cell={"class": "complete"})
t = ax((1, 200, "99.00", "100.50", "09:35", "100.80", "scheduled", None), "100.51", "100.79", "0.273",
       "54.6", "s_out", flags=[CN, SC], eb="09:35", lvl="E0", xc=CBS)
f.run(A_EXEC, ra(lvl="E0"), "E0, S1. " + W10 + "Open and close of bar 09:35.", [t],
      {A2: asn([t], 1, "99.00", "100.25", "risk")},
      orders=[od("open", 1, 200, "09:35", ("09:35", "100.50"), date=A2, lvl="E0")],
      cell={"class": "complete"})
for n in NB:
    t = an(n, (1, 166, "99.00", "100.50", "09:35", "100.80", "scheduled", None), "99.0",
           "115.50000000000004", 0.3, 49.634)
    f.run([n], {}, "Six rows, so the day is traded (IC-05: five or fewer are not). The sixth row is both the "
          "entry row and the last row: out at its close. The notebook has no gap rule and no flag.", [t],
          {A1: NB1, A2: nsn([t], 1)})
f.acase("A: nothing after bar 09:36", "Long. Bars 09:37 to 15:59 are missing, every one G-notrade. Bar "
        "09:36 opens at 100.60 and closes at 100.75.",
        {A2: aday(AL, [("09:35", "09:35", "100.50")],
                  {"09:36": ("100.60", "100.90", "100.30", "100.75")})},
        gaps=[[A2, "09:37-15:59", "G-notrade"]])
t = ax((1, 200, "99.00", "100.60", "09:36", "100.75", "scheduled", None), "100.61", "100.74", "0.123",
       "24.6", "s_out", flags=[CN, SC], xc=CBS)
f.run(A_EXEC, ra(), "E1, S1. " + W10 + "Open and close of bar 09:36.", [t],
      {A2: asn([t], 1, "99.00", "100.25", "risk")},
      orders=[od("open", 1, 200, "09:35", ("09:36", "100.60"), date=A2)], cell={"class": "complete"})
LATER = ["11:00", "11:30", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30", "15:00", "15:30"]


def b10(groups, last):
    """The 10:30 decision and the ten after it, which carry the last price."""
    ds = {"10:30": dc("135.00", S64, "132.00", "132.00", vw(*groups[:2]))}
    ds.update({t_: dc(last, S64, "132.00", "132.00", vw(*groups)) for t_ in LATER})
    ac = dict({t_: (1, "none", [CAR]) for t_ in LATER}, **{"10:30": (0, "open_long")})
    return ds, ac


G10 = [("132.00", 1000, 59), (tp3("135.30", "132.50", "135.00"), 1, 1)]
B29 = ["132.60", "135.30", "132.50", "135.00", 1]
SEG10 = ("09:30", "10:28", "132.00", 1000)
f.case("B: nothing after bar 10:29", "Bar 10:29 closes at 135.00, above UB = 134.0625. Bars 10:30 to 15:59 "
       "are missing, every one G-notrade.", {T: day(SEG10, bars={"10:29": B29})},
       gaps=[[T, "10:30-15:59", "G-notrade"]])
ds, ac = b10(G10, "135.00")
for specs, v_, n, nt, extra in ((["B0-paper"], False, 757, "-6.813", {}),
                                (["B1-paper"], True, 757, "-6.813", {}),
                                (["B2-paper"], True, 1462, "-13.158", vol(N_STD))):
    t = bp((1, "10:29", "135.00", "10:29", "135.00", "scheduled"), n, "135.001", "134.999", "-0.009", nt,
           flags=[SC], xc=CBS)
    f.run(specs, r_paper(), W10 + "The latest bar is the decision bar, which is also the entry bar: one print "
          "is both the entry and the exit, and the trade loses its costs. The ten later decisions carry "
          "135.00 and hold. A Strategy B position carries no carried_through flag (IC-52).", [t],
          {T: bsn([t], [CAR], **extra)}, {T: acted(ds, ac, v_)}, cell={"class": "complete"})
for specs, k_, dv in ((CODE[:2], "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm")):
    f.run(specs, {}, "Row 10:29 is the day's last row. A signal read there has no later row and earns "
          "nothing: no order, no trade. The missing minutes are verified: resolved. "
          + N_STD["t" + k_] + ".", [],
          {T: cses([], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv))},
          {T: signals(QUIET, {"10:00": 0})}, cell=WH)
B30, B31 = ["135.10", "135.40", "134.90", "135.30", 1], ["135.20", "135.60", "135.10", "135.50", 1]
f.case("B: nothing after bar 10:31", "Bar 10:31 opens at 135.20 and closes at 135.50. Bars 10:32 to 15:59 "
       "are missing, every one G-notrade.",
       {T: day(SEG10, bars={"10:29": B29, "10:30": B30, "10:31": B31})},
       gaps=[[T, "10:32-15:59", "G-notrade"]])
G31 = G10 + [(tp3("135.40", "134.90", "135.30"), 1, 1), (tp3("135.60", "135.10", "135.50"), 1, 1)]
ds, ac = b10(G31, "135.50")
t = bx((1, "10:31", "135.20", "10:31", "135.50", "scheduled"), 757, "135.21", "135.49", "0.273",
       "206.661", flags=[SC], xc=CBS)
for sp_, ex in ((X1, {}), (X2, vol(N_STD))):
    f.run(sp_, xrun(T), "E1, S1. " + W10 + "Open and close of bar 10:31. The later decisions carry 135.50 "
          "and hold.", [t], {T: bsn([t], [CAR], **ex)}, {T: acted(ds, ac)},
          orders=[od("open", 1, 757, "10:30", ("10:31", "135.20"))], cell={"class": "complete"})
for specs, k_, dv, nt in ((CODE[:2], "C", None, "373.694"), ([CODE[2]], "CP2", "sp", "636.956"),
                          ([CODE[3]], "CM2", "sm", "644.351")):
    t = bc((1, "10:29", "135.00", "10:31", "135.50", "scheduled"), N_STD[k_], nt)
    f.run(specs, {}, "Row 10:29 is a decision row with two later rows: in at 135.00, out at the day's last "
          "row, 135.50. " + N_STD["t" + k_] + ".", [t],
          {T: cses([t], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv))},
          {T: signals(dict(QUIET, **{"10:30": ds["10:30"]}), {"10:00": 0, "10:30": 1})}, cell=WH)
f.case("B: nothing after bar 10:30", "Bar 10:30 opens at 135.10 and closes at 135.30. Bars 10:31 to 15:59 "
       "are missing, every one G-notrade.", {T: day(SEG10, bars={"10:29": B29, "10:30": B30})},
       gaps=[[T, "10:31-15:59", "G-notrade"]])
ds, ac = b10(G31[:3], "135.30")
t = bx((1, "10:30", "135.10", "10:30", "135.30", "scheduled"), 757, "135.11", "135.29", "0.173",
       "130.961", flags=[SC], xc=CBS, lvl="E0")
f.run(EXEC, xrun(T, lvl="E0"), "E0, S1. " + W10 + "Open and close of bar 10:30.", [t],
      {T: bsn([t], [CAR])}, {T: acted(ds, ac)},
      orders=[od("open", 1, 757, "10:30", ("10:30", "135.10"), lvl="E0")], cell={"class": "complete"})

# ================================================================ S-11

f = fixture("S-11", "equity_status on the order row")
THRU = ["filled_through_stop"]
f.acase("A: known, then unknown", "Session 1: long, filled at 98.90 beyond the stop 99.00, closed at the "
        "next open. Session 2: bar 09:36 is missing, G-data, after a long was decided. Session 3: short, "
        "filled at 101.15 beyond the stop 101.00, closed at the next open.",
        {A1: aday(AL, [("09:35", "09:35", "100.50"), ("09:37", "09:37", "99.25"),
                       ("09:38", "15:59", "100.90")], {"09:36": ("98.90", "99.30", "98.60", "99.20")}),
         A2: aday(AL, OUT3, omit=["09:36"]),
         A3: aday(AS, [("09:35", "09:35", "99.50"), ("09:37", "09:37", "100.80"),
                       ("09:38", "15:59", "99.10")], {"09:36": ("101.15", "101.50", "100.60", "100.70")})},
        cal=3, gaps=[[A2, "09:36", "G-data"]])
t1 = ax((1, 200, "99.00", "98.90", "09:37", "99.25", "through_stop", "next_bar_open_scenario"), "98.91",
        "99.24", "0.323", "64.6", "s_stop", date=A1, flags=THRU, xc=CBS, adv=("98.60", "98.59", "-65.4"))
t3 = ax((-1, None, "101.00", "101.15", "09:37", "100.80", "through_stop", "next_bar_open_scenario"),
        "101.14", "100.81", "0.323", None, "s_stop", date=A3, flags=THRU, xc=CBS,
        adv=("101.50", "101.51", None))
is_floor(200, F("25064.6") / 100, 1, "1.25")
f.run(A_EXEC, ra(first=A1), "Sessions 1 and 2 are read with known equity: 25,000, then 25,064.60 (200 = "
      "floor(250.646/1.25)). Session 2 has no recorded return, so session 3 is read with unknown equity: "
      "both its orders say so and have no share count, the closing order after the fill beyond the stop "
      "included.", [t1, t3],
      {A1: asn([t1], 1, "99.00", "100.25", "risk"),
       A2: asn([], 1, "99.00", "100.25", "risk", A=F("25064.6"), flags=[DQ], status="unpriced",
               ctx=["fill_reference"]),
       A3: asn([t3], -1, "101.00", "99.75", "risk", A=None, eq="unknown", flags=["equity_unknown"],
               status="unpriced")},
      orders=[od("open", 1, 200, "09:35", ("09:36", "98.90"), date=A1),
              od_stop(1, 200, "09:36:02", "09:37", "99.25", date=A1),
              od("open", 1, 200, "09:35", outcome="data_quality_unresolved", gap="G-data", date=A2),
              od("open", -1, None, "09:35", ("09:36", "101.15"), date=A3, eq="unknown"),
              od_stop(-1, None, "09:36:02", "09:37", "100.80", date=A3, eq="unknown")],
      cell={"class": "incomplete", "unpriced_own": [A2], "unpriced_equity_only": [A3],
            "equity_unknown_from": A3})
REV = [("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1), ("10:30", "10:30", "135.10", 1),
       ("10:31", "11:28", "135.20", 1), ("11:29", "11:29", "129.00", 1), ("11:30", "11:30", "128.90", 1),
       ("11:31", "15:58", "128.80", 1), ("15:59", "15:59", "128.00", 1)]
f.case("B: known, then unknown", "Sessions 17 and 19 are the same day: long at 10:30, reversed at 11:30, "
       "held to the close. In session 18 a long is decided at 10:30 and bar 10:31 is missing, G-data.",
       {D[17]: day(*REV), D[19]: day(*REV),
        D[18]: day(("09:30", "10:28", "128.00", 1000), ("10:29", "10:29", "131.50", 1),
                   ("10:30", "10:30", "131.60", 1), ("10:32", "15:58", "131.70", 1),
                   ("15:59", "15:59", "132.00", 1))}, cal=19, gaps=[[D[18], "10:31", "G-data"]])
RL1 = (1, "10:31", "135.20", "11:31", "128.80", "signal")
RS1 = (-1, "11:31", "128.80", "15:59", "128.00", "scheduled")
k1 = bx(RL1, 757, "135.21", "128.79", "-6.427", "-4865.239", date=D[17])
k2 = bx(RS1, 757, "128.79", "128.01", "0.773", "585.161", date=D[17])
u1 = bx(RL1, None, "135.21", "128.79", "-6.427", None, date=D[19])
u2 = bx(RS1, None, "128.79", "128.01", "0.773", None, date=D[19])
sd18 = b1.stdev((STD + ["128.00"])[2:17], 13)
assert Decimal("0.02") / sd18 > 1
is_floor(747, F("95719.922"), 1, "128.00")
OPL = {"position_before": 0, "action": "open_long"}
f.run(EXEC, xrun(T), "Session 18 is read with 95,719.922 and orders 747 = floor(95719.922/128); its order "
      "finds a data gap, so it has no recorded return. The three orders of session 19 carry unknown and no "
      "share count. The prices of session 19 are those of session 17.", [k1, k2, u1, u2],
      {D[17]: bsn([k1, k2]),
       D[18]: bsn([], [DQ], A=F("95719.922"), status="unpriced", ctx=["fill_reference"]),
       D[19]: bsn([u1, u2], ["equity_unknown"], A=None, eq="unknown", status="unpriced")},
      {D[17]: {"10:30": OPL, "11:30": {"position_before": 1, "action": "reverse_to_short"}},
       D[18]: {"10:30": OPL},
       D[19]: {"10:30": OPL, "11:30": {"position_before": 1, "action": "reverse_to_short"}}},
      orders=[od("open", 1, 757, "10:30", ("10:31", "135.20"), date=D[17]),
              od("close", 1, 757, "11:30", ("11:31", "128.80"), date=D[17]),
              od("open", -1, 757, "11:30", ("11:31", "128.80"), date=D[17]),
              od("open", 1, 747, "10:30", outcome="data_quality_unresolved", gap="G-data", date=D[18]),
              od("open", 1, None, "10:30", ("10:31", "135.20"), date=D[19], eq="unknown"),
              od("close", 1, None, "11:30", ("11:31", "128.80"), date=D[19], eq="unknown"),
              od("open", -1, None, "11:30", ("11:31", "128.80"), date=D[19], eq="unknown")],
      cell={"class": "incomplete", "unpriced_own": [D[18]], "unpriced_equity_only": [D[19]],
            "equity_unknown_from": D[19]})
f.na(A_PAPER + NB + PAPER + CODE, "The file has no order rows (INTERFACE 3.4).")

# ================================================================ S-12

f = fixture("S-12", "What an ordinary run may not ask for, and one Grid set that is allowed")


def grid(a, b_, s, c):
    return {"scenario": "Grid", "s_in": a, "s_out": b_, "s_stop": s, "c": c}


def named(sc, **kw):
    return dict({"scenario": sc}, **kw)


BIG = aday(AL, OUT3[:2] + [("09:37", "10:59", "100.70"), ("11:01", "15:58", "110.50"),
                           ("15:59", "15:59", "111.00")], {"11:00": ("102.00", "118.50", "102.00", "110.00")})
NC, NM, NS = "cost_not_defined", "margin_not_defined", "setting_not_defined"
OF_S1 = dict(s_in="0.01", s_out="0.01", s_stop="0.01", c="0.0035")
BAD = [({"cost": grid("0.0075", "0.0075", "0.01", "0.0035")}, NC,
        "Grid: 0.0075 is not a level of VAL 5 for s_in and s_out."),
       ({"cost": grid("0.01", "0.01", "0.04", "0.0035")}, NC, "Grid: 0.04 is not a level for s_stop."),
       ({"cost": grid("0.01", "0.01", "0.01", "0.001")}, NC,
        "Grid: 0.001 is neither the file's paper commission nor 0.0035 nor 0.005."),
       ({"cost": grid("0.01", "0.02", "0.01", "0.0035")}, NC,
        "Grid: both are levels, but the grid has s_in = s_out."),
       ({"cost": named("fixture", **OF_S1)}, NC,
        "A cost scenario called fixture is not defined (IC-86, IC-89), here with the figures of S1."),
       ({"cost": named("fixture", **RUN_FOUR["test"]["cost"])}, NC,
        "The same with the four figures of S-2, which a run now hands over beside itself."),
       ({"cost": dict(named("S1"), s_in="0.01")}, NC, "An extra key in cost beside S1 (IC-87)."),
       ({"cost": dict(grid("0.01", "0.01", "0.01", "0.0035"), f="0")}, NC,
        "An extra key in cost beside the four of Grid (IC-87)."),
       ({"margin": named("fixture", long="2.00", short="1.50")}, NM,
        "A margin scenario called fixture is not defined (IC-89)."),
       ({"margin": named("fixture", long="1.00", short="1.00")}, NM,
        "The same with the caps of M-1x: the name is not defined."),
       ({"margin": "M-paper"}, NM, "M-paper is a fixed figure of the paper files, not a scenario an "
                                   "-exec run can select (SPEC 3, IC-89)."),
       ({"margin": "M-broker-written"}, NM, "M-broker-written is unset and not built (SPEC 3)."),
       ({"margin": named("M-1x", long="1.00")}, NM, "An extra key in margin (IC-87)."),
       ({"target_R": "10"}, NS, "target_R is a fixed figure of the file and not a setting, also at its own "
                                "value."),
       ({"cost": named("fixture", **OF_S1), "A_0": "50000"}, NS,
        "An A_0 override and a fixture cost: the override is tested first (INTERFACE 2).")]
f.acase("Strategy A", "The day of S-1, long, stopped out at 99.00.", {A2: aday(AL, OUT3, STOPL)})
for ch, why_, w in BAD + [({"A_0": "25000"}, NS, "A_0 is a fixed figure and not a setting, also at the "
                                                 "file's own value.")]:
    f.run(A_EXEC, ra(**ch), w, refusal=why_)
row = (1, 200, "99.00", "100.60", "11:00", "99.00", "stop", LVL)
for c_, lits in (("0.005", ("100.6025", "98.97", "-1.6425", "-328.5")),
                 ("0.0005", ("100.6025", "98.97", "-1.6335", "-326.7"))):
    g = grid("0.0025", "0.0025", "0.03", c_)
    t = ax(row, *lits, leg="s_stop", cost=("0.0025", "0.0025", "0.03", c_))
    f.run(A_EXEC, ra(cost=g), "Allowed: 0.0025 for s_in and s_out, 0.03 for s_stop, c = %s%s. The entry pays "
          "0.0025, the stop 0.03." % (c_, ", the file's own paper commission" if c_ == "0.0005" else ""),
          [t], {A2: asn([t], 1, "99.00", "100.25", "risk")})
f.run(A_PAPER, {"overrides": {"target_R": "10"}}, "target_R is a fixed figure of the file and not a setting, "
      "also at its own value.", refusal=NS)
for v in ("25000", "50000"):
    f.run(A_PAPER + NB, {"overrides": {"A_0": v}}, "A_0 is a fixed figure and not a setting%s."
          % (", also at the file's own value" if v == "25000" else ""), refusal=NS)
f.run(A_PAPER, dict(rp(), margin={"scenario": "M-paper"}), "A paper file has no margin field. Its cap of 4 is "
      "fixed, so naming M-paper is refused with that field's reason (IC-79).", refusal=NM)
f.acase("target_R in the notebook files", "Entry 100.50, stop 99.00. Bar 11:00 opens at 102.00 and trades to "
        "118.50, beyond 10 times the stop distance (115.50); the last close is 111.00.", {A2: BIG})
S10R = "115.50000000000004"
for sid, own, row, mv, nt, w in (
        ("A-nb2025", "inf", ("15:59", "111.00", "scheduled", None), 10.5, 1742.834,
         "No target: held to the last close."),
        ("A-nb2026", "10", ("11:00", None, "target", None), 15.0, 2489.834, "Out at the target.")):
    t = an(sid, (1, 166, "99.00", "100.50") + row, "99.0", S10R, mv, nt)
    for run, w_ in (({}, "No override. "), ({"overrides": {"target_R": own}}, "target_R is a setting of this file "
                                            "and %s is its own value: the run is ordinary and nothing changes "
                                            "(IC-89). " % own)):
        f.run([sid], run, w_ + w, [t], {A1: NB1, A2: nsn([t], 1)})
    for v in ("5", "10" if own == "inf" else "inf"):
        f.run([sid], {"overrides": {"target_R": v}}, "target_R is %s in this file, settled and with no "
              "alternative: %s is refused%s." % (own, v, " (IC-06)" if own == "inf" else ""), refusal=NS)
f.case("Strategy B", "Long at 10:30, held to the close.", {T: day(*LH)})
for ch, why_, w in BAD + [({"cost": grid("0.01", "0.01", "0.01", "0.0005")}, NC,
                           "Grid: 0.0005 is the paper commission of Strategy A. This file's own is "
                           "0.0035."),
                          ({"A_0": "100000"}, NS, "A_0 is a fixed figure and not a setting, also at the "
                                                  "file's own value.")]:
    f.run(EXEC, xrun(T, **ch), w.replace("is a fixed figure of the file and not a setting, also at its own "
                                         "value", "is not a setting of a Strategy B file"), refusal=why_)
t = bx((1, "10:31", "135.20", "15:59", "136.00", "scheduled"), 757, "135.2025", "135.9975", "0.785",
       "594.245", cost=("0.0025", "0.0025", "0.03", "0.005"))
f.run(EXEC, xrun(T, cost=grid("0.0025", "0.0025", "0.03", "0.005")), "Allowed. Entry and scheduled exit pay "
      "0.0025; s_stop = 0.03 is not paid.", [t], {T: bsn([t])})
for v in ("100000", "200000"):
    f.run(PAPER + CODE, {"overrides": {"A_0": v}}, "A_0 is a fixed figure and not a setting%s."
          % (", also at the file's own value" if v == "100000" else ""), refusal=NS)
f.run(PAPER + CODE, {"overrides": {"target_R": "10"}}, "Strategy B has no target and no such setting.",
      refusal=NS)
f.run(PAPER, r_paper(margin=None) and dict(r_paper(), margin={"scenario": "M-paper"}), "A paper file has no "
      "margin field (IC-79).", refusal=NM)

# IC-87: strings that are not decimal strings. Each stands for a value that would be allowed, so the form alone is at fault.
WD12 = " \"%s\"%s. It stands for %s, which would be allowed, but it is not a decimal string (IC-87)."
FORM = " (a fraction)", " (an exponent)", " (no digit before the point)", " (a space after it)", " (a space before it)", " (a plus sign)"


def malformed(specs, go, lam):
    for k, v, fm, val in (("feed", "1/3", 0, "a third of a second"), ("wait", "1e1", 1, "10 seconds"),
                          ("proc", ".5", 2, "half a second"), ("tx", "1 ", 3, "1 second"),
                          ("feed", " 1", 4, "1 second"), ("wait", "+1", 5, "1 second")):
        dl = tuple(v if n == k else x for n, x in zip(("feed", "wait", "proc", "tx"), ("1", "0", "1", "1")))
        f.run(specs, go(dl=dl), "The delay %s is" % k + WD12 % (v, FORM[fm], val), refusal="delay_condition")
    for v, fm, val in (("1/3", 0, "a third of a second"), ("1e3", 1, "1000 seconds"), (".5", 2, "half a second"),
                       ("2 ", 3, "2 seconds")) if lam else ():
        f.run(specs, xrun(A2, lam=v), "lambda_stop is" + WD12 % (v, FORM[fm], val), refusal="delay_condition")
    OK4 = ("0.01", "0.01", "0.01", "0.0035")
    for who, ks, vs in (("s_in and s_out are", (0, 1), ("1/100", "1e-2", ".01", "0.01 ")),
                        ("s_stop is", (2,), ("3/100", "3e-2", ".03", "0.03 ")),
                        ("c is", (3,), ("1/200", "5e-3", ".005", "0.005 "))):
        for fm, v in enumerate(vs):
            g = grid(*[v if i in ks else x for i, x in enumerate(OK4)])
            f.run(specs, go(cost=g), "Grid: %s" % who + WD12 % (
                v, FORM[fm], {(0, 1): "0.01", (2,): "0.03", (3,): "0.005"}[ks]), refusal=NC)


f.acase("Strategy A: strings that are not decimal strings", "The day of the first case. In a refused run one string "
        "is changed at a time.",
        {A2: aday(AL, OUT3, STOPL)})
malformed(A_EXEC, ra, True)
ODD = ("1/3", "1e1", ".5", "1 ")
NOLOOK = "IC-87: a field that a run does not use is not looked at, whatever it holds. "
UNUSED = {"delays": dict(zip(("feed", "wait", "proc", "tx"), ODD)), "lambda_stop": "1/3"}
W0E = NOLOOK + "At E0 all four delays count as zero (INTERFACE 2), so the four strings that are not decimal strings change nothing. "
WNO = NOLOOK + "This file has neither delays nor lambda_stop (IC-79), so strings that are not decimal strings change nothing there. "
t = ax((1, 200, "99.00", "100.50", "11:00", "99.00", "stop", LVL), "100.51", "98.99", "-1.527", "-305.4", "s_stop", eb="09:35",
       lvl="E0")
f.run(A_EXEC, ra(lvl="E0", dl=ODD), "Allowed. E0, S1. " + W0E + "lambda_stop is tested at every entry level and is valid. 200 = "
      "250/1.25.", [t], {A2: asn([t], 1, "99.00", "100.25", "risk")},
      orders=[od("open", 1, 200, "09:35", ("09:35", "100.50"), date=A2, lvl="E0")])
r = (1, 166, "99.00", "100.50", "11:00", "99.00", "stop", LVL)
t = ap(r, "100.50", "99.00", "-1.501", "-249.166")
f.run(A_PAPER, dict(rp(), **UNUSED), "Allowed. " + WNO + "166 = floor(250/1.50).", [t], {A2: asn([t], 1, "99.00", "100.50", "risk")})
for n in NB:
    t = an(n, r, "99.0", "115.50000000000004", -1.5, -249.166)
    f.run([n], dict(UNUSED), "Allowed. " + WNO + "166 = floor(250/1.50).", [t], {A1: NB1, A2: nsn([t], 1)})
f.case("Strategy B: strings that are not decimal strings", "The day of the case \"Strategy B\". In a refused run one string is "
       "changed at a time.", {T: day(*LH)})
malformed(EXEC, lambda **kw: xrun(T, **kw), False)
t = bx((1, "10:30", "135.10", "15:59", "136.00", "scheduled"), 757, "135.11", "135.99", "0.873", "660.861", lvl="E0")
f.run(EXEC, xrun(T, lvl="E0", dl=ODD), "Allowed. E0, S1. " + W0E + N_STD["tP"] + "; in B2-exec cap_d = 1.00 binds.", [t], {T: bsn([t])},
      orders=[od("open", 1, 757, "10:30", ("10:30", "135.10"), lvl="E0")])
for sid, n, net in (("B0-paper", 757, "750.187"), ("B1-paper", 757, "750.187"), ("B2-paper", 1462, "1448.842")):
    t = bp(LP, n, "135.001", "135.999", "0.991", net)
    f.run([sid], dict(r_paper(), **UNUSED), "Allowed. " + WNO + N_STD["tP2" if n == 1462 else "tP"] + ".", [t], {T: bsn([t])})
for specs, k_, dv, net in ((CODE[:2], "C", None, "752.694"), ([CODE[2]], "CP2", "sp", "1282.956"),
                           ([CODE[3]], "CM2", "sm", "1297.851")):
    t = bc(LP, N_STD[k_], net)
    f.run(specs, dict(UNUSED), "Allowed. " + WNO + N_STD["t" + k_] + ".", [t],
          {T: cses([t], N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None, b2=bool(dv))}, cell=WH)

# ================================================================ S-13

f = fixture("S-13", "Test inputs: each one at work, and each refusal")
TI = "test_input_not_defined"
T40, CAPS = {"A_0": "40000"}, {"cap": {"long": "0.50", "short": "0.40"}}
ZERO4 = dict(s_in="0", s_out="0", s_stop="0", c="0")


def beside(run, **kw):
    """A run with test inputs beside it (IC-89)."""
    return dict(run, test=kw)


EMPTY = "An empty object of test inputs is the same as none (IC-89): the result of the run without one. "
f.acase("A: long, through the target", "Entry 100.50 (paper, notebook) or 100.60 (E1), stop 99.00. Bar 11:00 "
        "opens at 102.00 and trades to 118.50, beyond every target; the last close is 111.00.",
        {A2: BIG})
W1 = "99/100.5 in doubles gives the stop 99.0; 166 = floor(250/1.5). "
for inp_, m_, tg_, mv, nt, w in (
        (None, None, S10R, 10.5, 1742.834, "No target: held to the last close, 111.00."),
        ({}, None, S10R, 10.5, 1742.834, EMPTY + "No target: held to the last close, 111.00."),
        ({"target_R": "10"}, 10.0, S10R, 15.0, 2489.834, "Target 100.5 x (1 + 10 x stop) = 115.50000000000004; "
         "118.5 is strictly above it."),
        ({"target_R": "2.5"}, 2.5, "104.25000000000003", 3.75, 622.334, "Target 100.5 x (1 + 2.5 x stop) = "
         "104.25000000000003: the multiple handed over is the one used.")):
    r = (1, 166, "99.00", "100.50") + (("11:00", None, "target", None) if m_ else
                                       ("15:59", "111.00", "scheduled", None))
    t = an("A-nb2025", r, "99.0", tg_, mv, nt, multiple=m_)
    f.run(["A-nb2025"], {} if inp_ is None else beside({}, **inp_), W1 + w, [t], {A1: NB1, A2: nsn([t], 1)})
for A, n, nt5, nt6, np_ in ((25000, 166, None, 2489.834, "2489.834"), (40000, 266, 2792.734, 3989.734,
                                                                       "3989.734")):
    ti = A == 40000
    w = "A_0 = %d%s: %d = floor(%d/1.5). " % (A, " as a test input" if ti else "", n, A // 100)
    first = dict(NB1, aum=A)
    if ti:
        t = an("A-nb2025", (1, n, "99.00", "100.50", "15:59", "111.00", "scheduled", None), "99.0", S10R,
               10.5, nt5, A=float(A))
        f.run(["A-nb2025"], beside({}, **T40), w + "The first row holds 40000.", [t],
              {A1: first, A2: nsn([t], 1, A=float(A))})
        f.run(["A-nb2025"], beside({"overrides": {"target_R": "inf"}}, **T40), w + "The override is the file's own "
              "value of another field than the test input: allowed, and without effect (IC-89).", [t],
              {A1: first, A2: nsn([t], 1, A=float(A))})
    t = an("A-nb2026", (1, n, "99.00", "100.50", "11:00", None, "target", None), "99.0", S10R, 15.0, nt6,
           A=float(A))
    f.run(["A-nb2026"], beside({}, **T40) if ti else {}, w + "Target 10 x the stop distance.", [t],
          {A1: first, A2: nsn([t], 1, A=float(A))})
    if not ti:
        f.run(["A-nb2026"], beside({}), EMPTY + w + "Target 10 x the stop distance.", [t],
              {A1: first, A2: nsn([t], 1, A=float(A))})
    t = ap((1, n, "99.00", "100.50", "11:00", "115.50", "target", None), "100.50", "115.50", "14.999", np_,
           A=A)
    f.run(A_PAPER, beside(rp(), **T40) if ti else rp(), w, [t],
          {A2: asn([t], 1, "99.00", "100.50", "risk", A=A)})
    if not ti:
        f.run(A_PAPER, beside(rp()), EMPTY + w, [t], {A2: asn([t], 1, "99.00", "100.50", "risk", A=A)})
R13 = ("99.00", "100.60", "11:00", "116.60", "target", None)
for run, n, lits, kw, rule, A, w in (
        (ra(), 200, ("100.61", "116.60", "15.983", "3196.6"), {}, "risk", 25000,
         "S1, M-1x: 200 = 250/1.25; the cap term is 249.4."),
        (ra(test={}), 200, ("100.61", "116.60", "15.983", "3196.6"), {}, "risk", 25000,
         EMPTY + "The run keeps its own cost and margin."),
        (ra(test=T40), 320, ("100.61", "116.60", "15.983", "5114.56"), {"A": 40000}, "risk", 40000,
         "A_0 = 40000 as a test input: 320 = 400/1.25; the cap term is 399.0."),
        (ra(margin=None, test=CAPS), 124, ("100.61", "116.60", "15.983", "1981.892"), {"flags": [CB]}, "cap",
         25000, "cap = 0.50 long, 0.40 short as a test input, margin null: 124 = floor(0.50 x 25000/100.25 = "
         "124.69), below 200. The caps of the file are not read, so A1 and A2 agree."),
        (ra(**RUN_FOUR), 200, ("100.63", "116.60", "15.968", "3193.6"), {"cost": FOUR}, "risk", 25000,
         "Four costs as a test input, cost null: the entry pays 0.03, the target fill nothing, 0.001 a side."),
        (ra(cost=None, test={"cost": ZERO4}), 200, ("100.60", "116.60", "16", "3200"),
         {"cost": ("0", "0", "0", "0")}, "risk", 25000, "Four costs of zero are inside the bounds.")):
    t = ax((1, n) + R13, *lits, leg="none", **kw)
    f.run(A_EXEC, run, w, [t], {A2: asn([t], 1, "99.00", "100.25", rule, A=A)})
NZ = "no_order_zero_size"


def no_size(side, stop, pref, A):
    s = dict(ses([], [NZ], A=1), A=A, ret=0)
    s.update(direction=side, stop=F(stop), P_ref=F(pref), R_plan=side * (F(pref) - F(stop)), size_rule="risk")
    return s


W0 = "A_0 = 0 is inside the bounds. The count is zero: no order, zero return, equity known (SPEC 0.3)."
f.run(A_PAPER, beside(rp(), A_0="0"), W0, [], {A2: no_size(1, "99.00", "100.50", 0)})
f.run(A_EXEC, ra(test={"A_0": "0"}), W0, [], {A2: no_size(1, "99.00", "100.25", 0)}, orders=[])
f.acase("A: short, held to the close", "Entry 99.40 (E1), stop 101.00, last close 98.80.",
        {A2: aday(AS, [("09:35", "09:35", "99.50"), ("09:36", "09:36", "99.40"), ("09:37", "15:58", "99.30"),
                       ("15:59", "15:59", "98.80")])})
for run, n, net, fl, rule, w in (
        (ra(), 200, "114.6", [APX], "risk", "S1, M-1x: 200 = 250/1.25; the cap term is 250.6."),
        (ra(margin=None, test=CAPS), 100, "57.3", [APX, CB], "cap", "The short cap of the same test input: 100 = "
         "floor(0.40 x 25000/99.75 = 100.25). With the long cap it would be 125.")):
    t = ax((-1, n, "101.00", "99.40", "15:59", "98.80", "scheduled", None), "99.39", "98.81", "0.573", net,
           "s_out", flags=fl)
    f.run(A_EXEC, run, w, [t], {A2: asn([t], -1, "101.00", "99.75", rule)})

A15 = {"A_0": "150000"}
f.case("B: long, held to the close", "Long at 10:30: 135.00 (paper, code), 135.20 (E1). Last close 136.00.",
       {T: day(*LH)})
L13 = {"10:30": O1030["10:30"]}
for A, ti in ((100000, False), (150000, True)):
    w = "A_0 = %d%s. " % (A, " as a test input" if ti else "")
    for sid, n, net, sd in (("B0-paper", 757, "750.187", 0), ("B1-paper", 757, "750.187", 0),
                            ("B2-paper", 1462, "1448.842", 1)) if not ti else (
                               ("B0-paper", 1136, "1125.776", 0), ("B1-paper", 1136, "1125.776", 0),
                               ("B2-paper", 2193, "2173.263", 1)):
        is_floor(n, A, F(min(Decimal(4), Decimal("0.02") / N_STD["sd"])) if sd else 1, "132.00")
        t = bp(LP, n, "135.001", "135.999", "0.991", net)
        f.run([sid], beside(r_paper(), **A15) if ti else r_paper(), w + ("%d = floor(%d x 1.93065/132)."
              if sd else "%d = floor(%d/132).") % (n, A), [t], {T: bsn([t], A=A)})
        if not ti:
            f.run([sid], beside(r_paper()), EMPTY + "%d shares." % n, [t], {T: bsn([t], A=A)})
    n, net = (1136, "878.128") if ti else (757, "585.161")
    LX = (1, "10:31", "135.20", "15:59", "136.00", "scheduled")
    t = bx(LX, n, "135.21", "135.99", "0.773", net)
    f.run(EXEC, xrun(T, test=A15 if ti else None), w + "S1, M-1x: %d = floor(%d/132); in B2-exec the cap of "
          "1.00 binds." % (n, A), [t], {T: bsn([t], A=A)})
    if not ti:
        f.run(EXEC, xrun(T, test={}), EMPTY + "The run keeps its own cost and margin: 757 shares.", [t],
              {T: bsn([t], A=A)})
    for specs, n, dv, net in ((CODE[:2], 758, None, "752.694"), ([CODE[2]], 1292, "sp", "1282.956"),
                              ([CODE[3]], 1307, "sm", "1297.851")) if not ti else (
                                 (CODE[:2], 1136, None, "1128.048"), ([CODE[2]], 1938, "sp", "1924.434"),
                                 ([CODE[3]], 1960, "sm", "1946.28")):
        lev = F(Decimal("0.02") / N_STD[dv]) if dv else 1
        t = bc(LP, b1.is_round(n, A, lev, "132.00"), net)
        for run, e_ in (((beside({}, **A15), ""),) if ti else (({}, ""), (beside({}), EMPTY))):
            f.run(specs, run, e_ + w + "%d = round(%d x %.5f/132). The rows never written "
                  "hold the starting capital." % (n, A, lev), [t],
                  {D[1]: {"literal_row": "not_in_loop", "aum": A}, D[14]: {"literal_row": "skipped", "aum": A},
                   T: cses([t], n, "132.00", "132.00", A=float(A), dvol=N_STD[dv] if dv else None, b2=bool(dv))},
                  cell=WH)
CB2 = {"cap": {"long": "1.50", "short": "0.40"}}
t = bx(LX, 757, "135.21", "135.99", "0.773", "585.161")
f.run(X1, xrun(T, margin=None, test=CB2), "A cap may be handed to any -exec file. B1-exec has no leverage cap "
      "(IC-31), so nothing changes: 757.", [t], {T: bsn([t])})
t = bx(LX, 1136, "135.21", "135.99", "0.773", "878.128")
f.run(X2, xrun(T, margin=None, test=CB2), "cap = 1.50 long, below 0.02/sd = 1.93065: 1136 = floor(150000/132).",
      [t], {T: bsn([t])})
t = bx(LX, 757, "135.23", "135.995", "0.763", "577.591", cost=FOUR)
f.run(EXEC, xrun(T, **RUN_FOUR), "The four costs of S-2: the entry pays 0.03, the scheduled exit 0.005, 0.001 a "
      "side.", [t], {T: bsn([t])})
for specs, run in ((["B0-paper"], r_paper()), (["B1-paper"], r_paper()), (EXEC, xrun(T))):
    f.run(specs, beside(run, A_0="0"), W0, [], {T: dict(ses([], [NZ], A=1), A=0, ret=0)},
          {T: acted(L13, {"10:30": (0, "open_long", [NZ])}, specs != ["B0-paper"])},
          orders=[] if specs == EXEC else None)
f.case("B: short, held to the close", "Short at 10:30, E1 at 128.80. Last close 128.00.",
       {T: day(("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "129.00", 1),
               ("10:30", "10:30", "128.90", 1), ("10:31", "15:58", "128.80", 1),
               ("15:59", "15:59", "128.00", 1))})
for specs, run, n, net, w in (
        (EXEC, xrun(T), 757, "585.161", "S1, M-1x: 757 = floor(100000/132)."),
        (X1, xrun(T, margin=None, test=CB2), 757, "585.161", "No leverage cap in B1-exec: 757."),
        (X2, xrun(T, margin=None, test=CB2), 303, "234.219", "The short cap of the same test input: 303 = "
         "floor(0.40 x 100000/132 = 303.03).")):
    t = bx((-1, "10:31", "128.80", "15:59", "128.00", "scheduled"), n, "128.79", "128.01", "0.773", net)
    f.run(specs, run, w, [t], {T: bsn([t])})

f.acase("refusals", "The runs of this case are refused before any bar is read. The bars are those of the first "
        "case.", {A2: aday(AL, OUT3)})
C4 = RUN_FOUR["test"]["cost"]


def less(d, k):
    return {a: v for a, v in d.items() if a != k}


NOT25 = [s for s in ALL_A + ALL_B if s != "A-nb2025" and s not in A_EXEC + EXEC]
for v, w in (("0", "zero"), ("-10", "below zero"), ("NaN", "not a number")):
    f.run(["A-nb2025"], beside({}, target_R=v), "target_R must be a decimal above zero; %s is %s." % (v, w),
          refusal=TI)
f.run(NOT25, beside({}, target_R="10"), "Only A-nb2025 takes target_R.", refusal=TI)
f.run(A_EXEC, ra(test={"target_R": "10"}), "Only A-nb2025 takes target_R.", refusal=TI)
f.run(EXEC, xrun(A2, test={"target_R": "10"}), "Only A-nb2025 takes target_R.", refusal=TI)
for v, w in (("-1", "below zero"), ("NaN", "not a number")):
    f.run(["A-nb2025"] + NOT25, beside({}, A_0=v), "A_0 must be a decimal of zero or more; %s is %s." % (v, w),
          refusal=TI)
    f.run(A_EXEC, ra(test={"A_0": v}), "The same, in an -exec file.", refusal=TI)
    f.run(EXEC, xrun(A2, test={"A_0": v}), "The same, in an -exec file.", refusal=TI)
f.run(["A-nb2025"] + NOT25, beside({}, cap={"long": "2.00", "short": "1.50"}), "Only an -exec file takes cap.",
      refusal=TI)
f.run(["A-nb2025"] + NOT25, beside({}, cost=C4), "Only an -exec file takes cost.", refusal=TI)
for specs, go in ((A_EXEC, ra), (EXEC, lambda **kw: xrun(A2, **kw))):
    for cap, w in (({"long": "0", "short": "1.50"}, "the long cap is zero; both must be above zero"),
                   ({"long": "2.00", "short": "0"}, "the short cap is zero"),
                   ({"long": "2.00", "short": "-1.50"}, "the short cap is below zero"),
                   ({"long": "four", "short": "1.50"}, "the long cap is not a number"),
                   ({"long": "2.00"}, "the short cap is not given"),
                   ({"long": "2.00", "short": "1.50", "scenario": "fixture"}, "another key inside cap")):
        f.run(specs, go(margin=None, test={"cap": cap}), "cap: %s." % w, refusal=TI)
    for c_, w in ((dict(C4, s_out="-0.005"), "s_out is below zero"), (dict(C4, c="-0.001"), "c is below zero"),
                  (dict(C4, s_in="NaN"), "s_in is not a number"), (less(C4, "s_stop"), "s_stop is not given"),
                  (dict(C4, scenario="fixture"), "another key inside cost")):
        f.run(specs, go(cost=None, test={"cost": c_}), "cost: %s." % w, refusal=TI)
    WJ = "%s: %s is a JSON number. Its value is inside the bounds, but every number is a decimal string (IC-89)."
    for cap, w in (({"long": 2, "short": "1.50"}, "the long cap, 2,"),
                   ({"long": "2.00", "short": 1.5}, "the short cap, 1.5,")):
        f.run(specs, go(margin=None, test={"cap": cap}), WJ % ("cap", w), refusal=TI)
    for c_, w in ((dict(C4, s_in=0.03), "s_in, 0.03,"), (dict(C4, c=0), "c, 0,")):
        f.run(specs, go(cost=None, test={"cost": c_}), WJ % ("cost", w), refusal=TI)
    f.run(specs, go(test={"cap": {"long": "2.00", "short": "1.50"}}), "cap, and the run also sets margin.",
          refusal=TI)
    f.run(specs, go(test={"cost": C4}), "cost, and the run also sets cost.", refusal=TI)
    f.run(specs, go(cost="Gross", margin=None, test=dict(CAPS, cost=C4)), "cap is allowed; cost is not, because "
          "the run also sets cost.", refusal=TI)
    f.run(specs, go(cost=None, margin=None, test=CAPS), "The cap is handed over and the cost is not: a null cost is "
          "none of the scenarios.", refusal=NC)
    f.run(specs, go(cost=None, margin=None, test={"cost": C4}), "The cost is handed over and the cap is not: a null "
          "margin is none of the scenarios.", refusal=NM)
    f.run(specs, go(cost=None, margin="M-paper", test={"cost": C4}), "A valid test input does not excuse the "
          "margin scenario.", refusal=NM)
    f.run(specs, go(test={"A_0": "-1"}, window_rule="W-other", target_R="10"), "An invalid test input and two "
          "invalid overrides: the test input is tested first (INTERFACE 2).", refusal=TI)
f.run(["A-nb2025"], beside({}, target_R="inf"), "inf is the file's own value and not a decimal: it is not handed "
      "over (IC-89).", refusal=TI)
WO = ("The same key in the overrides and as a test input: the override is the field the test input replaces, at any "
      "value%s. Tested before the override itself. ")
for v, w in (("10", ", here the same multiple"), ("inf", ", here the file's own, which alone would be allowed")):
    f.run(["A-nb2025"], beside({"overrides": {"target_R": v}}, target_R="10"), WO % w, refusal=TI)
for specs, own, go in ((A_PAPER + NB, "25000", None), (A_EXEC, "25000", ra), (PAPER + CODE, "100000", None),
                       (EXEC, "100000", lambda **kw: xrun(A2, **kw))):
    for v, w in ((own, ", here the file's own"), ("40000", ", here the same amount")):
        f.run(specs, go(test=T40, A_0=v) if go else beside({"overrides": {"A_0": v}}, **T40), WO % w, refusal=TI)
f.run(["A-nb2025"], beside({"overrides": {"A_0": "25000"}}, target_R="10"), "The override has another name than the test "
      "input, which is allowed. A_0 is in no file's settings, so the override is refused for itself.", refusal=NS)
f.run(["A-nb2025"], beside({"overrides": {"target_R": "10"}}, **T40), "The test input is allowed. The override asks for a "
      "multiple the file does not have.", refusal=NS)
WN = "%s is no test input (IC-89): %s. The run itself, and everything else in it, is allowed.%s"
for sid, go, key, v, w, ok in (
        ("A2-paper.touch", beside, "risk_fraction", "0.02", "it is a fixed figure of the file", T40),
        ("A1-exec", None, "risk_fraction", "0.02", "it is a fixed figure of the file", CAPS),
        ("B1-paper", beside, "window_rule", "W-strict", "it is a setting, and belongs in the overrides", A15),
        ("B2-exec.text", None, "window", "20", "it is a fixed figure of the file", {"cost": C4}),
        ("A-nb2025", beside, "commission_per_share", "0.001", "it is a fixed figure of the file", {"target_R": "10"}),
        ("B1-code-py", beside, "min_commission_per_order", "0", "it is a fixed figure of the file", A15)):
    for more, end in (({}, " Alone."), (ok, " Beside %s, which this file takes." % list(ok)[0])):
        ti_ = dict(more, **{key: v})
        if go:
            run = go({} if sid in NB + CODE else rp(), **ti_)
        else:
            kw = dict({"cap": {"margin": None}, "cost": {"cost": None}}.get(list(more)[0], {}) if more else {}, test=ti_)
            run = ra(**kw) if sid in A_EXEC else xrun(A2, **kw)
        f.run([sid], run, WN % (key, w, end), refusal=TI)
WJ = "%s: %d is a JSON number. Its value is inside the bounds, but every number is a decimal string (IC-89)."
f.run(["A-nb2025"], beside({}, target_R=10), WJ % ("target_R", 10), refusal=TI)
for sid, run, v in (("A2-paper.touch", beside(rp(), A_0=40000), 40000), ("A-nb2025", beside({}, A_0=40000), 40000),
                    ("A1-exec", ra(test={"A_0": 40000}), 40000), ("B1-paper", beside(rp(), A_0=150000), 150000),
                    ("B2-exec.text", xrun(A2, test={"A_0": 150000}), 150000),
                    ("B1-code-py", beside({}, A_0=150000), 150000)):
    f.run([sid], run, WJ % ("A_0", v), refusal=TI)

# IC-87: the same strings in each of the four test inputs
WF = "%s is \"%s\"%s. It stands for %s, which is inside the bounds, but it is not a decimal string (IC-87, IC-89)."
for fm, v in enumerate(("10/1", "1e1", ".5", "10 ", " 10", "+10")):
    f.run(["A-nb2025"], beside({}, target_R=v), WF % ("target_R", v, FORM[fm], "0.5" if fm == 2 else "10"), refusal=TI)
for sid, go, a in (("A2-paper.touch", rp, "40000"), ("A-nb2025", None, "40000"), ("A1-exec", ra, "40000"),
                   ("B1-paper", rp, "150000"), ("B2-exec.text", lambda: xrun(A2), "150000"), ("B1-code-py", None, "150000")):
    for fm, v in enumerate((a + "/1", a[:-4] + "e4", ".5", a + " ", " " + a, "+" + a)):
        f.run([sid], beside(go() if go else {}, A_0=v), WF % ("A_0", v, FORM[fm], "0.5" if fm == 2 else a), refusal=TI)
for specs, go in ((A_EXEC, ra), (EXEC, lambda **kw: xrun(A2, **kw))):
    for fm, (v, w) in enumerate((("1/2", "0.3e0"), ("5e-1", "3/10"), (".50", ".30"), ("0.50 ", "0.30 "))):
        f.run(specs, go(margin=None, test={"cap": {"long": v, "short": "0.40"}}), WF % ("cap: long", v, FORM[fm], "0.50"),
              refusal=TI)
        f.run(specs, go(margin=None, test={"cap": {"long": "0.50", "short": w}}), WF % (
            "cap: short", w, FORM[(1, 0, 2, 3)[fm]], "0.30"), refusal=TI)
    for k, v, fm, val in (("s_in", "3/100", 0, "0.03"), ("s_out", "5e-3", 1, "0.005"), ("s_stop", ".05", 2, "0.05"),
                          ("c", "0.001 ", 3, "0.001")):
        f.run(specs, go(cost=None, test={"cost": dict(C4, **{k: v})}), WF % ("cost: " + k, v, FORM[fm], val), refusal=TI)

# ================================================================ S-14

CTH, THRU1 = "carried_through_halt", "filled_through_stop"
NBF, SGN, SGR = {"notrade_record": "nextbar_fill"}, {"lifetime_rule": "SG-nextbar"}, {"lifetime_rule": "SG-reopen"}
DONE, HOLE = {"class": "complete"}, {"class": "incomplete"}
GN, GH, GD = "G-notrade", "G-halt", "G-data"
SIDES = {1: ("99.00", "100.25"), -1: ("101.00", "99.75")}
EB = "09:36"


def gaps_(d, *g):
    return [[d, a, k] for a, k in g if k]


def halt_(d, a, z=None):
    return [{"date": d, "start": a, "end": z}]


def a_exec(run, why, tr, side, oo, flags=(), lost=None):
    """The two Strategy A -exec files. lost = the context when the session has no recorded return."""
    stop, pref = SIDES[side]
    kw = dict(status="unpriced", ctx=[lost]) if lost else {}
    f.run(A_EXEC, run, why, tr, {A2: asn(tr, side, stop, pref, "risk", flags=flags, **kw)}, orders=oo,
          cell=dict(HOLE, unpriced_own=[A2]) if lost else DONE)


def a_paper(why, tr, side, pref, flags=(), lost=None):
    kw = dict(status="unpriced", ctx=[lost]) if lost else {}
    f.run(A_PAPER, rp(), why, tr, {A2: asn(tr, side, SIDES[side][0], pref, "risk", flags=flags, **kw)},
          cell=dict(HOLE, unpriced_own=[A2]) if lost else DONE)


def oa(side, bar_, px, **kw):
    """The opening order of an E1 run, filled at the bar given."""
    return od("open", side, 200, "09:35", (bar_, px), date=A2, **kw)


def upto(segs, tau):
    """VWAP of the stated bars that end at tau or before. segs: (from, to, price or (o, h, l, c), volume)."""
    end, pv, v = ff.t2m(tau), F(0), 0
    for a, z, p, vol_ in segs:
        n = min(ff.t2m(z), end - 1) - ff.t2m(a) + 1
        if n > 0:
            tp_ = F(p) if isinstance(p, str) else tp3(*p[1:4])
            pv, v = pv + tp_ * vol_ * n, v + vol_ * n
    return pv / v


def bday(segs):
    """The day those bars make."""
    out = {"segments": [list(s) for s in segs if isinstance(s[2], str)]}
    b_ = {s[0]: [*s[2], s[3]] for s in segs if not isinstance(s[2], str)}
    return dict(out, bars=b_) if b_ else out


def told(segs, *rows):
    """Decisions, each stated: (tau, price, position before, action[, flags]). O = PC = 132."""
    ds = {r[0]: dc(r[1], S64, "132.00", "132.00", upto(segs, r[0])) for r in rows}
    return ds, {r[0]: tuple(r[2:]) for r in rows}


def b_paper(run, why, rows, dec=None, flags=(), lost=None, b0=None):
    """The three paper files. A row is (trade row, in, out, per share, net at 757, net at 1462, options),
    or a function of the share count. b0 = (rows, dec) where B0-paper does something else. lost = the
    contexts of the unknown inputs, for B0-paper and for the two files that read VWAP."""
    for sid, i in (("B0-paper", 0), ("B1-paper", 0), ("B2-paper", 1)):
        n = (757, 1462)[i]
        rr, dd = b0 if b0 and sid == "B0-paper" else (rows, dec)
        tr = [r(n) if callable(r) else bp(r[0], n, r[1], r[2], r[3], r[4 + i], **r[6]) for r in rr]
        kw = dict(status="unpriced", ctx=lost[0 if sid == "B0-paper" else 1]) if lost else {}
        dx = dd[sid] if isinstance(dd, dict) else dd
        f.run([sid], run, why, tr, {T: bsn(tr, flags, **dict(kw, **(vol(N_STD) if i else {})))},
              dx and {T: acted(*dx, sid != "B0-paper")}, cell=dict(HOLE, unpriced_own=[T]) if lost else DONE)


def b_exec(run, why, tr, oo, dec=None, flags=(), lost=None):
    """The four -exec files: 757 shares in each (cap_d = 1.00 binds in B2-exec)."""
    kw = dict(status="unpriced", ctx=lost) if lost else {}
    f.run(EXEC, run, why, tr, {T: bsn(tr, flags, **kw)}, dec and {T: acted(*dec)}, orders=oo,
          cell=dict(HOLE, unpriced_own=[T]) if lost else DONE)


CARR = dict(flags=[SC], xc=CBS)
LATE = dict(ec=NBO)
QUIET10 = ("09:30", "10:28", "132.00", 1000)

f = fixture("S-14", "The three exits in the entry's own bar: IC-83, provisional and not approved")
PV = "IC-83, a provisional reading that the user has not approved. "
W7A = ("Case 7a: the last regular bar is missing, G-notrade, and every minute after the fill bar is G-notrade or "
       "G-halt. The latest existing bar is the fill bar, and SPEC 2.6 takes the scheduled exit from its close: "
       "scheduled_exit_carried, a conditional scenario, no scheduled_exit_approx. ")
f.acase("7a, A: short, nothing after bar 09:35", PV + "Bar 09:35 opens at 99.50 and closes at 99.10. Bars 09:36 to "
        "15:59 are missing, every one G-notrade.",
        {A2: aday(AS, [], {"09:35": ("99.50", "99.80", "98.90", "99.10")})},
        gaps=gaps_(A2, ("09:36-15:59", GN)))
a_paper(W7A + "Minutes 09:36 to 15:58 pass with the position open: carried_through_notrade.",
        [ap((-1, 166, "101.00", "99.50", "09:35", "99.10", "scheduled", None), "99.50", "99.10", "0.399", "66.234",
            flags=[CN, SC], xc=CBS)], -1, "99.50")
a_exec(ra(lvl="E0"), "E0, S1. " + W7A, [ax((-1, 200, "101.00", "99.50", "09:35", "99.10", "scheduled", None),
       "99.49", "99.11", "0.373", "74.6", "s_out", flags=[CN, SC], eb="09:35", lvl="E0", xc=CBS)], -1,
       [oa(-1, "09:35", "99.50", lvl="E0")])
a_exec(ra(), "E1: the fill reference, bar 09:36, is missing. The order expires, zero return: no entry, so no exit.",
       [], -1, [od("open", -1, 200, "09:35", outcome="expired", gap=GN, date=A2)], flags=[EXP])
f.acase("7a, A: long, a halt between the entry and the close", PV + "Bar 09:36 opens at 100.60 and closes at 100.40. "
        "Nothing trades after it. The missing minutes are G-notrade, except 11:00 to 11:59, which a halt covers. "
        "The halt ends at 12:00:00, before the close.",
        {A2: aday(AL, [("09:35", "09:35", "100.50")], {"09:36": ("100.60", "100.90", "100.30", "100.40")})},
        gaps=gaps_(A2, ("09:37-10:59", GN), ("11:00-11:59", GH), ("12:00-15:59", GN)),
        halts=halt_(A2, "11:00:00", "12:00:00"))
a_exec(ra(), "E1, S1. " + W7A + "Both carried_through flags: minutes of both classes pass with the position open.",
       [ax((1, 200, "99.00", "100.60", EB, "100.40", "scheduled", None), "100.61", "100.39", "-0.227", "-45.4",
           "s_out", flags=[CTH, CN, SC], xc=CBS)], 1, [oa(1, EB, "100.60")])
a_paper("Not case 7a: the paper entry is bar 09:35, and bar 09:36 exists after it. The carried exit is that bar's "
        "close.", [ap((1, 166, "99.00", "100.50", EB, "100.40", "scheduled", None), "100.50", "100.40", "-0.101",
                      "-16.766", flags=[CTH, CN, SC], xc=CBS)], 1, "100.50")
f.acase("7a, A: short, the halt runs from the next minute to the last", PV + "Bar 09:36 opens at 99.40 and closes at "
        "99.15. A halt runs from 09:37:00 to 15:59:00: minutes 09:37 to 15:58 are G-halt. Trading may resume at "
        "15:59:00 and nothing prints: that minute is G-notrade.",
        {A2: aday(AS, [("09:35", "09:35", "99.50")], {"09:36": ("99.40", "99.60", "99.00", "99.15")})},
        gaps=gaps_(A2, ("09:37-15:58", GH), ("15:59", GN)), halts=halt_(A2, "09:37:00", "15:59:00"))
a_exec(ra(), "E1, S1. " + W7A + "The halt is not in force at the close. No G-notrade minute lies before the last one, "
       "which belongs to the scheduled-exit table alone (IC-27): no carried_through_notrade.",
       [ax((-1, 200, "101.00", "99.40", EB, "99.15", "scheduled", None), "99.39", "99.16", "0.223", "44.6", "s_out",
           flags=[CTH, SC], xc=CBS)], -1, [oa(-1, EB, "99.40")])
f.acase("7a, A: long at E2", PV + "Bar 09:37 opens at 100.70 and closes at 100.90. Bars 09:38 to 15:59 are missing, "
        "every one G-notrade.", {A2: aday(AL, OUT3[:2], {"09:37": ("100.70", "101.00", "100.50", "100.90")})},
        gaps=gaps_(A2, ("09:38-15:59", GN)))
a_exec(ra(lvl="E2"), "E2, S1: the decision bar is 09:35 (100.50, above the stop), the fill bar 09:37. " + W7A,
       [ax((1, 200, "99.00", "100.70", "09:37", "100.90", "scheduled", None), "100.71", "100.89", "0.173", "34.6",
           "s_out", flags=[CN, SC], xc=CBS, eb="09:37", lvl="E2")], 1,
       [od("open", 1, 200, "09:36", ("09:37", "100.70"), date=A2)])
f.acase("7a, A: an extended order", PV + "Bars 09:36 to 13:59 are missing, bar 14:00 opens at 100.70 and closes at "
        "100.55, bars 14:01 to 15:59 are missing; every one G-notrade.",
        {A2: aday(AL, [("09:35", "09:35", "100.50")], {"14:00": ("100.70", "100.90", "100.40", "100.55")})},
        gaps=gaps_(A2, ("09:36-13:59", GN), ("14:01-15:59", GN)))
for ov in (SGN, NBF):
    a_exec(ra(**ov), "%s = %s: the order is filled at the open of bar 14:00, the next that exists. "
           % tuple(ov.items())[0] + W7A,
           [ax((1, 200, "99.00", "100.70", "14:00", "100.55", "scheduled", None), "100.71", "100.54", "-0.177",
               "-35.4", "s_out", flags=[CN, SC], xc=CBS, eb="14:00")], 1,
           [oa(1, "14:00", "100.70", gap=GN, life="SG-nextbar", expiry="14:01:00")])
a_paper("Not case 7a: entered at bar 09:35, carried to bar 14:00, the latest that exists.",
        [ap((1, 166, "99.00", "100.50", "14:00", "100.55", "scheduled", None), "100.50", "100.55", "0.049", "8.134",
            flags=[CN, SC], xc=CBS)], 1, "100.50")

LAST_L = {"15:59": ("100.60", "101.20", "100.40", "101.00")}
LAST_S = {"15:59": ("99.40", "99.60", "98.60", "98.80")}


def day_7b(side):
    """Strategy A, only the last regular bar exists after bar 09:35."""
    return aday(AL, [("09:35", "09:35", "100.50")], LAST_L) if side == 1 else \
        aday(AS, [("09:35", "09:35", "99.50")], LAST_S)


W7B = ("Case 7b: the extended opening order fills at the open of the last regular bar, and the scheduled exit takes "
       "that bar's close. An ordinary scheduled exit. ")
HALT7B = halt_(A2, "09:35:30", "15:59:00")
f.acase("7b, A: long, no trade before the last minute", PV + "Bars 09:36 to 15:58 are missing, every one G-notrade. "
        "Bar 15:59 opens at 100.60 and closes at 101.00, inside the stop and the target.", {A2: day_7b(1)},
        gaps=gaps_(A2, ("09:36-15:58", GN)))
for ov in (SGN, NBF):
    a_exec(ra(**ov), "%s = %s. " % tuple(ov.items())[0] + W7B + "No carried_through flag: the position was not open in "
           "the missing minutes.",
           [ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99", "0.373", "74.6",
               "s_out", flags=[APX], eb="15:59")], 1,
           [oa(1, "15:59", "100.60", gap=GN, life="SG-nextbar", expiry="16:00:00")])
a_paper("Entered at bar 09:35, whose open is the paper file's own price: carried to the last bar, an ordinary exit "
        "in another bar.", [ap((1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "100.50", "101.00",
                               "0.499", "82.834", flags=[CN])], 1, "100.50")
f.acase("7b, A: short, a halt to the last minute", PV + "A halt from 09:35:30, after the decision, to 15:59:00. Bars "
        "09:36 to 15:58 are missing, G-halt. Bar 15:59 opens at 99.40 and closes at 98.80.", {A2: day_7b(-1)},
        gaps=gaps_(A2, ("09:36-15:58", GH)), halts=HALT7B)
a_exec(ra(**SGR), "SG-reopen: filled at the open of the first bar after the resumption. " + W7B,
       [ax((-1, 200, "101.00", "99.40", "15:59", "98.80", "scheduled", None), "99.39", "98.81", "0.573", "114.6",
           "s_out", flags=[APX], eb="15:59")], -1,
       [oa(-1, "15:59", "99.40", gap=GH, life="SG-reopen", expiry="16:00:00")])

BL = ("10:29", "10:29", ("132.60", "135.30", "132.50", "135.00"), 1)
BS = ("10:29", "10:29", ("131.50", "131.60", "128.90", "129.00"), 1)


def hold(segs, side, last, taus=LATER, first=None):
    """The 10:30 decision, which opens, and the later ones named, which carry the last price and hold."""
    return told(segs, ("10:30", first or last, 0, "open_long" if side == 1 else "open_short"),
                *[(t_, last, side, "none", [CAR]) for t_ in taus])


H3 = (("10:30-11:14", GN), ("11:15-13:44", GH), ("13:45-15:59", GN))
G = [QUIET10, BS]
f.case("7a, B paper: short, a halt between the entry and the close", PV + "Bar 10:29 closes at 129.00, below LB = "
       "129.9375. Nothing trades after it: G-notrade, except 11:15 to 13:44, which a halt covers, 11:15:00 to "
       "13:45:00.", {T: bday(G)}, gaps=gaps_(T, *H3), halts=halt_(T, "11:15:00", "13:45:00"))
ONE = "In a paper file the entry is that same close: one print is both the entry and the exit. "
b_paper(r_paper(), W7A + ONE + "The later decisions carry 129.00 and hold.",
        [((-1, "10:29", "129.00", "10:29", "129.00", "scheduled"), "128.999", "129.001", "-0.009", "-6.813",
          "-13.158", CARR)], hold(G, -1, "129.00"), [CAR])
G = [QUIET10, BL]
f.case("7a, B paper: long, a halt to the last minute", PV + "Bar 10:29 closes at 135.00, above UB = 134.0625. Minute "
       "10:30 is G-notrade, 10:31 to 15:58 are G-halt (halt 10:31:00 to 15:59:00), 15:59 is G-notrade.",
       {T: bday(G)}, gaps=gaps_(T, ("10:30", GN), ("10:31-15:58", GH), ("15:59", GN)),
       halts=halt_(T, "10:31:00", "15:59:00"))
b_paper(r_paper(), W7A + ONE + "The halt is not in force at the close.",
        [((1, "10:29", "135.00", "10:29", "135.00", "scheduled"), "135.001", "134.999", "-0.009", "-6.813",
          "-13.158", CARR)], hold(G, 1, "135.00"), [CAR])
XS = [QUIET10, BS, ("10:30", "10:30", "128.90", 1), ("10:31", "10:31", ("128.80", "129.20", "128.60", "129.10"), 1)]
XL = [QUIET10, BL, ("10:30", "10:30", "135.10", 1), ("10:31", "10:31", ("135.20", "135.70", "135.00", "135.60"), 1)]
SL = (-1, "10:31", "128.80", "10:31", "129.10", "scheduled")
f.case("7a, B -exec: short, a halt between the entry and the close", PV + "Bar 10:31 opens at 128.80 and closes at "
       "129.10. Nothing trades after it: G-notrade, except 11:15 to 13:44, which a halt covers.", {T: bday(XS)},
       gaps=gaps_(T, ("10:32-11:14", GN), *H3[1:]), halts=halt_(T, "11:15:00", "13:45:00"))
b_exec(xrun(T), "E1, S1. " + W7A + "Open and close of bar 10:31.",
       [bx(SL, 757, "128.79", "129.11", "-0.327", "-247.539", **CARR)],
       [od("open", -1, 757, "10:30", ("10:31", "128.80"))], hold(XS, -1, "129.10", first="129.00"), [CAR])
f.case("7a, B -exec: long, a halt to the last minute", PV + "Bar 10:31 opens at 135.20 and closes at 135.60. Minutes "
       "10:32 to 15:58 are G-halt (halt 10:32:00 to 15:59:00), 15:59 is G-notrade.", {T: bday(XL)},
       gaps=gaps_(T, ("10:32-15:58", GH), ("15:59", GN)), halts=halt_(T, "10:32:00", "15:59:00"))
b_exec(xrun(T), "E1, S1. " + W7A + "Open and close of bar 10:31.",
       [bx((1, "10:31", "135.20", "10:31", "135.60", "scheduled"), 757, "135.21", "135.59", "0.373", "282.361",
           **CARR)], [od("open", 1, 757, "10:30", ("10:31", "135.20"))], hold(XL, 1, "135.60", first="135.00"), [CAR])


def end_day(px, *more):
    """A day inside the band to 15:27; bar 15:28 closes at px; then the bars given."""
    return [("09:30", "15:27", "132.00", 1000), ("15:28", "15:28", px, 1), *more]


def at1530(segs, px, side, flags=(CAR,)):
    return told(segs, ("15:00", "132.00", 0, "none"),
                ("15:30", px, 0, "open_long" if side == 1 else "open_short", list(flags)))


def late(side, sh, bar_, px, tau="15:30", lvl="E1", gap=GN, life="SG-nextbar"):
    """An opening order of Strategy B filled at an extended price, live to the end of the bar that fills it."""
    return od("open", side, sh, tau, (bar_, px), gap=gap, life=life, lvl=lvl, fc=NBO,
              expiry=ts(bar_, "60"))


G = end_day("135.00", ("15:45", "15:45", ("135.20", "135.60", "134.90", "135.50"), 1))
f.case("7a, B: an extended order at 15:45", PV + "Bar 15:28 closes at 135.00. Bars 15:29 to 15:44 and 15:46 to 15:59 "
       "are missing, every one G-notrade. Bar 15:45 opens at 135.20 and closes at 135.50.", {T: bday(G)},
       gaps=gaps_(T, ("15:29-15:44", GN), ("15:46-15:59", GN)))
R7 = (1, "15:45", "135.20", "15:45", "135.50", "scheduled")
W = ("SG-nextbar: the 15:30 order (135.00 carried, above the band) is filled at the open of bar 15:45, the next that "
     "exists. ")
b_paper(r_paper(**SGN), W + W7A + "Here the paper file's entry is an open, so the two prices are the open and the "
        "close of one bar.", [(R7, "135.201", "135.499", "0.291", "220.287", "425.442", dict(CARR, **LATE))],
        at1530(G, "135.00", 1), [CAR])
for lv in ("E1", "E0"):
    b_exec(xrun(T, lvl=lv, **SGN), lv + ", S1. " + W + W7A,
           [bx(R7, 757, "135.21", "135.49", "0.273", "206.661", lvl=lv, ec=NBO, **CARR)],
           [late(1, 757, "15:45", "135.20", lvl=lv)], at1530(G, "135.00", 1), [CAR])

END_L = end_day("135.00", ("15:59", "15:59", ("135.20", "136.30", "135.00", "136.10"), 1))
END_S = end_day("129.00", ("15:59", "15:59", ("128.80", "129.00", "127.60", "127.80"), 1))
R7L = (1, "15:59", "135.20", "15:59", "136.10", "scheduled")
R7S = (-1, "15:59", "128.80", "15:59", "127.80", "scheduled")
f.case("7b, B: long, no trade before the last minute", PV + "Bar 15:28 closes at 135.00. Bars 15:29 to 15:58 are "
       "missing, every one G-notrade. Bar 15:59 opens at 135.20 and closes at 136.10.", {T: bday(END_L)},
       gaps=gaps_(T, ("15:29-15:58", GN)))
b_paper(r_paper(**SGN), "SG-nextbar. " + W7B + "The exit is the paper file's own last close, idealised.",
        [(R7L, "135.201", "136.099", "0.891", "674.487", "1302.642", LATE)], at1530(END_L, "135.00", 1), [CAR])
for lv in ("E1", "E0"):
    b_exec(xrun(T, lvl=lv, **SGN), lv + ", S1, SG-nextbar. " + W7B,
           [bx(R7L, 757, "135.21", "136.09", "0.873", "660.861", lvl=lv, ec=NBO)],
           [late(1, 757, "15:59", "135.20", lvl=lv)], at1530(END_L, "135.00", 1), [CAR])
f.case("7b, B: short, no trade before the last minute", PV + "Bar 15:28 closes at 129.00. Bars 15:29 to 15:58 are "
       "missing, every one G-notrade. Bar 15:59 opens at 128.80 and closes at 127.80.", {T: bday(END_S)},
       gaps=gaps_(T, ("15:29-15:58", GN)))
b_paper(r_paper(**NBF), "notrade_record = nextbar_fill. " + W7B,
        [(R7S, "128.799", "127.801", "0.991", "750.187", "1448.842", LATE)], at1530(END_S, "129.00", -1), [CAR])
b_exec(xrun(T, **NBF), "E1, S1, notrade_record = nextbar_fill: the order row carries SG-nextbar. " + W7B,
       [bx(R7S, 757, "128.79", "127.81", "0.973", "736.561")], [late(-1, 757, "15:59", "128.80")],
       at1530(END_S, "129.00", -1), [CAR])
RE_S = [("09:30", "15:28", "132.00", 1000), ("15:29", "15:29", "129.00", 1), ("15:30", "15:30", "128.90", 1),
        ("15:59", "15:59", ("128.70", "128.80", "127.80", "127.90"), 1)]
f.case("7b, B -exec: short, a halt to the last minute", PV + "Bar 15:29 closes at 129.00. A halt runs from 15:30:30, "
       "after the decision, to 15:59:00. Bars 15:31 to 15:58 are missing, G-halt. Bar 15:59 opens at 128.70 and "
       "closes at 127.90.", {T: bday(RE_S)}, gaps=gaps_(T, ("15:31-15:58", GH)),
       halts=halt_(T, "15:30:30", "15:59:00"))
b_exec(xrun(T, **SGR), "E1, S1, SG-reopen. " + W7B,
       [bx((-1, "15:59", "128.70", "15:59", "127.90", "scheduled"), 757, "128.69", "127.91", "0.773", "585.161")],
       [late(-1, 757, "15:59", "128.70", gap=GH, life="SG-reopen")], at1530(RE_S, "129.00", -1, ()))

Q58 = ("09:30", "10:27", "132.00", 1000)
C_L = [Q58, ("10:28", "10:28", "135.00", 1), ("10:59", "10:59", ("134.80", "134.90", "132.90", "133.00"), 1),
       ("11:00", "15:58", "133.10", 1), ("15:59", "15:59", "133.40", 1)]
C_S = [Q58, ("10:28", "10:28", "129.00", 1), ("11:29", "11:29", ("129.10", "135.20", "129.00", "135.00"), 1),
       ("11:30", "11:30", "135.10", 1), ("11:31", "15:58", "135.30", 1), ("15:59", "15:59", "135.60", 1)]
W7C = ("Case 7c: the extended opening order fills at the open of the bar that ends at the decision, and the decision "
       "closes the position at that bar's close. ")
f.case("7c: a stop exit", PV + "Bar 10:28 closes at 135.00. Bars 10:29 to 10:58 are missing, every one G-notrade. Bar "
       "10:59 opens at 134.80 and closes at 133.00, inside the band and below the long stop.", {T: bday(C_L)},
       gaps=gaps_(T, ("10:29-10:58", GN)))
OPL_ = ("10:30", "135.00", 0, "open_long", [CAR])
R7C = (1, "10:59", "134.80", "10:59", "133.00", "signal")
R7H = (1, "10:59", "134.80", "15:59", "133.40", "scheduled")
D_L = told(C_L, OPL_, ("11:00", "133.00", 1, "close"), ("11:30", "133.10", 0, "none"))
D_H = told(C_L, OPL_, ("11:00", "133.00", 1, "none"), ("11:30", "133.10", 1, "none"))
b_paper(r_paper(**SGN), "SG-nextbar, long. The order is filled when the 11:00 decision comes, because its fill bar "
        "starts before 11:00 (IC-26). B1-paper and B2-paper: " + W7C + "B0-paper has no stop: it holds to the last "
        "close, another bar.",
        [(R7C, "134.801", "132.999", "-1.809", "-1369.413", "-2644.758", LATE)], D_L, [CAR],
        b0=([(R7H, "134.801", "133.399", "-1.409", "-1066.613", None, LATE)], D_H))
b_exec(xrun(T, **SGN), "E1, S1. The same entry. The 11:00 decision closes at the open of bar 11:01: an -exec file "
       "prices its orders after the decision, so case 7c cannot arise.",
       [bx((1, "10:59", "134.80", "11:01", "133.10", "signal"), 757, "134.81", "133.09", "-1.727", "-1307.339")],
       [late(1, 757, "10:59", "134.80", tau="10:30"), od("close", 1, 757, "11:00", ("11:01", "133.10"))], D_L, [CAR])
f.case("7c: a reversal", PV + "Bar 10:28 closes at 129.00. Bars 10:29 to 11:28 are missing, every one G-notrade. Bar "
       "11:29 opens at 129.10, below the band, and closes at 135.00, above it.", {T: bday(C_S)},
       gaps=gaps_(T, ("10:29-11:28", GN)))
D_S = told(C_S, ("10:30", "129.00", 0, "open_short", [CAR]), ("11:00", "129.00", 0, "working", [CAR]),
           ("11:30", "135.00", -1, "reverse_to_long"), ("12:00", "135.30", 1, "none"))
b_paper(r_paper(**NBF), "notrade_record = nextbar_fill, short. At 11:00 the order is still working and nothing is sent. "
        "It fills at the open of bar 11:29. " + W7C + "In all three files the 11:30 decision reverses: the short ends "
        "and the long starts at 135.00, the close of bar 11:29. The long is held to the last close.",
        [((-1, "11:29", "129.10", "11:29", "135.00", "signal"), "129.099", "135.001", "-5.909", "-4473.113",
          "-8638.958", LATE),
         ((1, "11:29", "135.00", "15:59", "135.60", "scheduled"), "135.001", "135.599", "0.591", "447.387", "864.042",
          {})], D_S, [CAR])
b_exec(xrun(T, **NBF), "E1, S1. The same entry at bar 11:29; both halves of the reversal are priced at the open of bar "
       "11:31, a later bar.",
       [bx((-1, "11:29", "129.10", "11:31", "135.30", "signal"), 757, "129.09", "135.31", "-6.227", "-4713.839"),
        bx((1, "11:31", "135.30", "15:59", "135.60", "scheduled"), 757, "135.31", "135.59", "0.273", "206.661")],
       [late(-1, 757, "11:29", "129.10", tau="10:30"), od("close", -1, 757, "11:30", ("11:31", "135.30")),
        od("open", 1, 757, "11:30", ("11:31", "135.30"))], D_S, [CAR])
NA7 = ("VAL 3, assertion 7, binds paper and -exec files. A %s takes what its code takes: %s.")
f.na(NB, NA7 % ("notebook file", "the rows present (S-10 has a day of six rows)"))
f.na(CODE, NA7 % ("code file", "the rows present, with no order lifetime (SPEC 4.10; S-10)"))

# ================================================================ S-15

f = fixture("S-15", "The cases next to those of S-14, and a halt that begins inside the last minute")
NX = "Next to case %s of IC-83 (provisional, not approved): "
WK = "One later bar takes the carried exit away from the entry's bar: its close is the last traded price. "
S35 = {"09:36": ("99.40", "99.60", "99.00", "99.15")}
L36 = {"09:36": ("100.60", "100.90", "100.30", "100.75")}
L35, SH35 = [("09:35", "09:35", "100.50")], [("09:35", "09:35", "99.50")]
f.acase("A: one later bar kept, early", NX % "7a" + "long. Bar 09:37 exists, the minute after the E1 fill, and closes at "
        "100.55. Bars 09:38 to 15:59 are missing, every one G-notrade.",
        {A2: aday(AL, L35, dict(L36, **{"09:37": ("100.70", "100.85", "100.50", "100.55")}))},
        gaps=gaps_(A2, ("09:38-15:59", GN)))
a_exec(ra(), "E1, S1. " + WK, [ax((1, 200, "99.00", "100.60", "09:37", "100.55", "scheduled", None), "100.61", "100.54",
       "-0.077", "-15.4", "s_out", flags=[CN, SC], xc=CBS)], 1, [oa(1, EB, "100.60")])
a_paper(WK, [ap((1, 166, "99.00", "100.50", "09:37", "100.55", "scheduled", None), "100.50", "100.55", "0.049", "8.134",
                flags=[CN, SC], xc=CBS)], 1, "100.50")
f.acase("A: one later bar kept, late", NX % "7a" + "short. Only bar 15:58 exists after bar 09:36; it closes at 98.95. "
        "The others are missing, every one G-notrade.",
        {A2: aday(AS, SH35, dict(S35, **{"15:58": ("99.20", "99.30", "98.90", "98.95")}))},
        gaps=gaps_(A2, ("09:37-15:57", GN), ("15:59", GN)))
a_exec(ra(), "E1, S1. " + WK, [ax((-1, 200, "101.00", "99.40", "15:58", "98.95", "scheduled", None), "99.39", "98.96",
       "0.423", "84.6", "s_out", flags=[CN, SC], xc=CBS)], -1, [oa(-1, EB, "99.40")])
a_paper(WK, [ap((-1, 166, "101.00", "99.50", "15:58", "98.95", "scheduled", None), "99.50", "98.95", "0.549", "91.134",
                flags=[CN, SC], xc=CBS)], -1, "99.50")
f.acase("A: the last bar kept", NX % "7a" + "long. Bars 09:37 to 15:58 are missing, G-notrade; bar 15:59 exists and closes "
        "at 100.90.", {A2: aday(AL, L35, dict(L36, **{"15:59": ("100.80", "101.00", "100.70", "100.90")}))},
        gaps=gaps_(A2, ("09:37-15:58", GN)))
a_exec(ra(), "E1, S1. The last regular bar exists: an ordinary scheduled exit.",
       [ax((1, 200, "99.00", "100.60", "15:59", "100.90", "scheduled", None), "100.61", "100.89", "0.273", "54.6",
           "s_out", flags=[APX, CN])], 1, [oa(1, EB, "100.60")])
a_paper("The last regular bar exists: an ordinary scheduled exit.",
        [ap((1, 166, "99.00", "100.50", "15:59", "100.90", "scheduled", None), "100.50", "100.90", "0.399", "66.234",
            flags=[CN])], 1, "100.50")


def around(first, hole, last="15:59"):
    """The minutes first to last as one run of G-notrade, with one minute left out."""
    a, h, z = ff.t2m(first), ff.t2m(hole), ff.t2m(last)
    return [("%s-%s" % (ff.m2t(x), ff.m2t(y)), GN) for x, y in ((a, h - 1), (h + 1, z)) if x <= y]


WD = ("The minute %s is %s: the market may have traded in it. The latest existing bar's close is not taken for the last "
      "traded price (IC-28). No recorded return, and no exit in the entry's bar. ")
for cls in (GD, None):
    say_ = "G-data" if cls else "in no class, which counts as a data gap"
    for nm, m35, m36 in (("the first minute after the entry", "09:36", "09:37"), ("a minute in the middle", "12:00",
                         "12:00"), ("the last minute", "15:59", "15:59")):
        fl = [] if nm.startswith("the first") else [CN]
        ctx = "scheduled_exit" if m35 == "15:59" else "open_position"
        w = "The position is open when the minute comes." if ctx == "open_position" else \
            "The minute is the scheduled exit's own."
        f.acase("A: %s, %s" % (nm, cls or "no class"), NX % "7a" + "long. Bars 09:36 to 15:59 are missing. Minute %s is "
                "%s, every other one G-notrade." % (m35, say_),
                {A2: aday(AL, [], {"09:35": ("100.50", "100.90", "100.20", "100.80")})},
                gaps=gaps_(A2, *around("09:36", m35), (m35, cls)))
        a_paper(WD % (m35, say_) + w, [a_open((1, 166, "99.00", "100.50"), eb="09:35", lvl="paper", flags=fl)], 1,
                "100.50", [DQ], ctx)
        a_exec(ra(lvl="E0"), "E0. " + WD % (m35, say_) + w,
               [a_open((1, 200, "99.00", "100.50"), eb="09:35", lvl="E0", flags=fl)], 1,
               [oa(1, "09:35", "100.50", lvl="E0")], [DQ], ctx)
        f.acase("A at E1: %s, %s" % (nm, cls or "no class"), NX % "7a" + "short. Bars 09:37 to 15:59 are missing. Minute "
                "%s is %s, every other one G-notrade." % (m36, say_), {A2: aday(AS, SH35, S35)},
                gaps=gaps_(A2, *around("09:37", m36), (m36, cls)))
        a_exec(ra(), "E1. " + WD % (m36, say_) + w, [a_open((-1, 200, "101.00", "99.40"), flags=fl)], -1,
               [oa(-1, EB, "99.40")], [DQ], ctx)
WH_ = ("The halt is in force at the close: the position cannot be closed in the session, and no return is recorded (SPEC "
       "2.6). The fill bar's close is not used. ")
f.acase("A: a halt in force at the close", NX % "7a" + "long. Bars 09:37 to 13:59 are missing, G-notrade. A halt begins at "
        "14:00:00 and trading does not resume: 14:00 to 15:59 are G-halt.", {A2: aday(AL, L35, L36)},
        gaps=gaps_(A2, ("09:37-13:59", GN), ("14:00-15:59", GH)), halts=halt_(A2, "14:00:00"))
a_exec(ra(), "E1. " + WH_, [a_open((1, 200, "99.00", "100.60"), flags=[CTH, CN])], 1, [oa(1, EB, "100.60")], [XU],
       "scheduled_exit")
a_paper(WH_, [a_open((1, 166, "99.00", "100.50"), eb="09:35", lvl="paper", flags=[CTH, CN])], 1, "100.50", [XU],
        "scheduled_exit")
f.acase("A: a halt in the last minute only", NX % "7a" + "short. Bars 09:37 to 15:58 are missing, G-notrade. A halt begins at "
        "15:59:00 and trading does not resume: 15:59 is G-halt.", {A2: aday(AS, SH35, S35)},
        gaps=gaps_(A2, ("09:37-15:58", GN), ("15:59", GH)), halts=halt_(A2, "15:59:00"))
a_exec(ra(), "E1. " + WH_, [a_open((-1, 200, "101.00", "99.40"), flags=[CN])], -1, [oa(-1, EB, "99.40")], [XU],
       "scheduled_exit")
P91 = "IC-91, a provisional reading that the user has not approved. "
H91 = ("A halt begins at 15:59:30, inside the last minute, and trading does not resume. The halt covers only a part of "
       "minute 15:59 and nothing trades in the rest, so its class is G-notrade, with a halt in force at the close. ")
H59 = ("Beside the case before, on the same bars: the halt begins at 15:59:00 and covers the whole last minute, whose class is "
       "G-halt. ")
W91 = ("The class of the last minute decides, not the halt record (IC-91): the exit is priced at the close of the latest "
       "existing bar. No carried_through_halt: the last minute belongs to the scheduled-exit table alone (IC-27). ")
W7X = "No bar exists after the entry's, so this is also case 7a of IC-83: the exit is the close of the entry's own bar. "
PART, WHOLE = "a halt that begins inside the last minute", "a halt over the whole last minute"
D91 = aday(AL, OUT3[:2] + [("09:37", "14:28", "100.70")], {"14:29": ("100.70", "101.00", "100.60", "100.95")})
W = "long. Bar 14:29 closes at 100.95 and nothing trades after it: bars 14:30 to 15:59 are missing. "
f.acase("A: %s, bars after the entry" % PART, P91 + W + H91 + "Minutes 14:30 to 15:58 are G-notrade.", {A2: D91},
        gaps=gaps_(A2, ("14:30-15:59", GN)), halts=halt_(A2, "15:59:30"))
a_exec(ra(), "E1, S1. " + W91, [ax((1, 200, "99.00", "100.60", "14:29", "100.95", "scheduled", None), "100.61", "100.94",
       "0.323", "64.6", "s_out", flags=[CN, SC], xc=CBS)], 1, [oa(1, EB, "100.60")])
a_paper(W91, [ap((1, 166, "99.00", "100.50", "14:29", "100.95", "scheduled", None), "100.50", "100.95", "0.449", "74.534",
                 flags=[CN, SC], xc=CBS)], 1, "100.50")
f.acase("A: %s, bars after the entry" % WHOLE, W + H59 + "Minutes 14:30 to 15:58 are G-notrade.", {A2: D91},
        gaps=gaps_(A2, ("14:30-15:58", GN), ("15:59", GH)), halts=halt_(A2, "15:59:00"))
WH1 = WH_.replace("The fill bar's close is not used", "The close of the latest existing bar is not used")
a_exec(ra(), "E1. " + WH1, [a_open((1, 200, "99.00", "100.60"), flags=[CN])], 1, [oa(1, EB, "100.60")], [XU],
       "scheduled_exit")
a_paper(WH1, [a_open((1, 166, "99.00", "100.50"), eb="09:35", lvl="paper", flags=[CN])], 1, "100.50", [XU],
        "scheduled_exit")
D91 = aday(AS, [], {"09:35": ("99.50", "99.70", "99.10", "99.30")})
W = ("short, entered at the open of bar 09:35 (paper, E0), which closes at 99.30. Nothing trades after it: bars 09:36 to 15:59 "
     "are missing. ")
f.acase("A: %s, no bar after 09:35" % PART, P91 + W + H91 + "Minutes 09:36 to 15:58 are G-notrade.", {A2: D91},
        gaps=gaps_(A2, ("09:36-15:59", GN)), halts=halt_(A2, "15:59:30"))
a_paper(W91 + W7X, [ap((-1, 166, "101.00", "99.50", "09:35", "99.30", "scheduled", None), "99.50", "99.30", "0.199", "33.034",
                       flags=[CN, SC], xc=CBS)], -1, "99.50")
a_exec(ra(lvl="E0"), "E0, S1. " + W91 + W7X, [ax((-1, 200, "101.00", "99.50", "09:35", "99.30", "scheduled", None), "99.49",
       "99.31", "0.173", "34.6", "s_out", flags=[CN, SC], eb="09:35", lvl="E0", xc=CBS)], -1,
       [oa(-1, "09:35", "99.50", lvl="E0")])
f.acase("A: %s, no bar after 09:35" % WHOLE, W + H59 + "Minutes 09:36 to 15:58 are G-notrade.", {A2: D91},
        gaps=gaps_(A2, ("09:36-15:58", GN), ("15:59", GH)), halts=halt_(A2, "15:59:00"))
a_paper(WH_, [a_open((-1, 166, "101.00", "99.50"), eb="09:35", lvl="paper", flags=[CN])], -1, "99.50", [XU], "scheduled_exit")
a_exec(ra(lvl="E0"), "E0. " + WH_, [a_open((-1, 200, "101.00", "99.50"), eb="09:35", lvl="E0", flags=[CN])], -1,
       [oa(-1, "09:35", "99.50", lvl="E0")], [XU], "scheduled_exit")
f.acase("A: %s, no bar after 09:36" % PART, P91 + "The bars of the case \"A: a halt in the last minute only\", short, whose last "
        "minute is G-halt. Bar 09:36 closes at 99.15. " + H91 + "Minutes 09:37 to 15:58 are G-notrade.",
        {A2: aday(AS, SH35, S35)}, gaps=gaps_(A2, ("09:37-15:59", GN)), halts=halt_(A2, "15:59:30"))
a_exec(ra(), "E1, S1. " + W91 + W7X, [ax((-1, 200, "101.00", "99.40", EB, "99.15", "scheduled", None), "99.39", "99.16",
       "0.223", "44.6", "s_out", flags=[CN, SC], xc=CBS)], -1, [oa(-1, EB, "99.40")])
a_paper(W91 + "The paper entry is bar 09:35, so the exit lies in a later bar.",
        [ap((-1, 166, "101.00", "99.50", EB, "99.15", "scheduled", None), "99.50", "99.15", "0.349", "57.934",
            flags=[CN, SC], xc=CBS)], -1, "99.50")
f.acase("A: an extended fill one bar before the last, no trade", NX % "7b" + "long. Bars 09:36 to 15:57 are missing, "
        "G-notrade. Bar 15:58 opens at 100.60 and closes at 100.85; bar 15:59 closes at 101.10.",
        {A2: aday(AL, L35, {"15:58": ("100.60", "100.90", "100.50", "100.85"),
                            "15:59": ("100.90", "101.20", "100.80", "101.10")})},
        gaps=gaps_(A2, ("09:36-15:57", GN)))
W58 = "The extended order fills at bar 15:58 and the scheduled exit is the close of bar 15:59, a later bar. "
for ov in (SGN, NBF):
    a_exec(ra(**ov), "%s = %s. " % tuple(ov.items())[0] + W58,
           [ax((1, 200, "99.00", "100.60", "15:59", "101.10", "scheduled", None), "100.61", "101.09", "0.473", "94.6",
               "s_out", flags=[APX], eb="15:58")], 1,
           [oa(1, "15:58", "100.60", gap=GN, life="SG-nextbar", expiry="15:59:00")])
f.acase("A: an extended fill one bar before the last, a halt", NX % "7b" + "short. A halt from 09:35:30 to 15:58:00. Bars "
        "09:36 to 15:57 are missing, G-halt. Bar 15:58 opens at 99.40 and closes at 99.10; bar 15:59 closes at 98.70.",
        {A2: aday(AS, SH35, {"15:58": ("99.40", "99.50", "99.00", "99.10"),
                             "15:59": ("99.00", "99.20", "98.60", "98.70")})},
        gaps=gaps_(A2, ("09:36-15:57", GH)), halts=halt_(A2, "09:35:30", "15:58:00"))
a_exec(ra(**SGR), "SG-reopen. " + W58,
       [ax((-1, 200, "101.00", "99.40", "15:59", "98.70", "scheduled", None), "99.39", "98.71", "0.673", "134.6", "s_out",
           flags=[APX], eb="15:58")], -1, [oa(-1, "15:58", "99.40", gap=GH, life="SG-reopen", expiry="15:59:00")])
f.acase("A: the gap of 7b under F-AX3, no trade", NX % "7b" + "the day of S-14, long.", {A2: day_7b(1)},
        gaps=gaps_(A2, ("09:36-15:58", GN)))
a_exec(ra(), "The rule of record: the order expires at 09:37:00, zero return. Bar 15:59 is not used.", [], 1,
       [od("open", 1, 200, "09:35", outcome="expired", gap=GN, date=A2)], [EXP])
f.acase("A: the gap of 7b under F-AX3, a halt", NX % "7b" + "the day of S-14, short.", {A2: day_7b(-1)},
        gaps=gaps_(A2, ("09:36-15:58", GH)), halts=HALT7B)
a_exec(ra(), "The rule of record: sent, no print in its lifetime, no recorded return. Bar 15:59 is not used.", [], -1,
       [od("open", -1, 200, "09:35", outcome="unobservable", gap=GH, date=A2)], [XU], "fill_reference")
WT = ("Filled beyond the stop. The closing order is priced in a later bar and never in the fill bar (SPEC 2.3). No later "
      "bar exists, so the case is treated as G-data (SPEC 2.5): no recorded return. ")


def od_lost(side, live, nxt, **kw):
    """A closing order after a fill beyond the stop that finds no later bar."""
    return dict(od_stop(side, 200, live, "09:37", "1"), outcome=DQ, fill_ts=None, ref_price=None, fill_class=None,
                fill_ref_bar_start_ts=nxt, **kw)


f.acase("A: an extended fill beyond the stop in the last bar", NX % "7b" + "long. Bars 09:36 to 15:58 are missing, "
        "G-notrade. Bar 15:59 opens at 98.90, below the stop 99.00, and closes at 99.50.",
        {A2: aday(AL, L35, {"15:59": ("98.90", "99.60", "98.70", "99.50")})}, gaps=gaps_(A2, ("09:36-15:58", GN)))
a_exec(ra(**SGN), "SG-nextbar. " + WT + "The closing order's minute, 16:00, lies at the close: gap_class none.",
       [a_open((1, 200, "99.00", "98.90"), eb="15:59", flags=[THRU1])], 1,
       [oa(1, "15:59", "98.90", gap=GN, life="SG-nextbar", expiry="16:00:00"), od_lost(1, "15:59:02", "16:00:00",
                                                                                          gap_class="none")],
       [DQ], "fill_reference")
f.acase("A: a fill beyond the stop and nothing after it", NX % "7a" + "short. Bar 09:36 opens at 101.20, above the stop "
        "101.00, and closes at 100.70. Bars 09:37 to 15:59 are missing, every one G-notrade.",
        {A2: aday(AS, SH35, {"09:36": ("101.20", "101.30", "100.60", "100.70")})}, gaps=gaps_(A2, ("09:37-15:59", GN)))
a_exec(ra(), "E1. " + WT, [a_open((-1, 200, "101.00", "101.20"), flags=[THRU1])], -1,
       [oa(-1, EB, "101.20"), od_lost(-1, "09:36:02", "09:37:00", gap_class=GN)], [DQ], "fill_reference")
WS = ("The bar touches the stop: a resting order, filled at its own level in the entry's bar. This exit is always allowed "
      "there, and it comes before the scheduled exit. ")
f.acase("A: the stop in an extended fill bar, the last of the day", NX % "7b" + "long. Bars 09:36 to 15:58 are missing, "
        "G-notrade. Bar 15:59 opens at 100.60, falls to 98.80 and closes at 100.70.",
        {A2: aday(AL, L35, {"15:59": ("100.60", "100.80", "98.80", "100.70")})}, gaps=gaps_(A2, ("09:36-15:58", GN)))
a_exec(ra(**SGN), "SG-nextbar. " + WS, [ax((1, 200, "99.00", "100.60", "15:59", "99.00", "stop", LVL), "100.61", "98.99",
       "-1.627", "-325.4", "s_stop", eb="15:59")], 1,
       [oa(1, "15:59", "100.60", gap=GN, life="SG-nextbar", expiry="16:00:00")])
f.acase("A: the stop in the fill bar and a data gap after it", NX % "7a" + "long. Bar 09:36 opens at 100.60, falls to 98.80 "
        "and closes at 100.70. Minute 09:37 is missing, G-data, and 09:38 to 15:59 are G-notrade.",
        {A2: aday(AL, L35, {"09:36": ("100.60", "100.80", "98.80", "100.70")})},
        gaps=gaps_(A2, ("09:37", GD), ("09:38-15:59", GN)))
a_exec(ra(), "E1. " + WS + "A gap after the position has closed has no effect.",
       [ax((1, 200, "99.00", "100.60", EB, "99.00", "stop", LVL), "100.61", "98.99", "-1.627", "-325.4", "s_stop")], 1,
       [oa(1, EB, "100.60")])
a_paper("Stopped in bar 09:36, the bar after the paper entry. The gap after it has no effect.",
        [ap((1, 166, "99.00", "100.50", EB, "99.00", "stop", LVL), "100.50", "99.00", "-1.501", "-249.166")], 1,
        "100.50")

# ---- Strategy B
G = [QUIET10, BS, ("10:30", "10:30", ("128.90", "129.30", "128.70", "128.80"), 1)]
f.case("B paper: one later bar kept, early", NX % "7a" + "short at 10:30, entry at the close of bar 10:29, 129.00. Bar 10:30 "
       "exists and closes at 128.80; bars 10:31 to 15:59 are missing, every one G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("10:31-15:59", GN)))
b_paper(r_paper(), WK, [((-1, "10:29", "129.00", "10:30", "128.80", "scheduled"), "128.999", "128.801", "0.191",
                         "144.587", "279.242", CARR)], hold(G, -1, "128.80", first="129.00"), [CAR])
G = XL + [("10:32", "10:32", ("135.50", "135.60", "135.20", "135.30"), 1)]
f.case("B -exec: one later bar kept, early", NX % "7a" + "long, entry at the open of bar 10:31, 135.20. Bar 10:32 exists and "
       "closes at 135.30; bars 10:33 to 15:59 are missing, every one G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("10:33-15:59", GN)))
b_exec(xrun(T), "E1, S1. " + WK, [bx((1, "10:31", "135.20", "10:32", "135.30", "scheduled"), 757, "135.21", "135.29",
       "0.073", "55.261", **CARR)], [od("open", 1, 757, "10:30", ("10:31", "135.20"))],
       hold(G, 1, "135.30", first="135.00"), [CAR])
G = [QUIET10, BL, ("15:58", "15:58", ("135.30", "135.50", "135.10", "135.40"), 1)]
f.case("B paper: one later bar kept, late", NX % "7a" + "long at 10:30, 135.00. Only bar 15:58 exists after it; it closes at "
       "135.40. The others are missing, every one G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("10:30-15:57", GN), ("15:59", GN)))
b_paper(r_paper(), WK, [((1, "10:29", "135.00", "15:58", "135.40", "scheduled"), "135.001", "135.399", "0.391", "295.987",
                         "571.642", CARR)], hold(G, 1, "135.00"), [CAR])
G = XS + [("15:58", "15:58", ("128.50", "128.70", "128.20", "128.30"), 1)]
f.case("B -exec: one later bar kept, late", NX % "7a" + "short, 128.80. Only bar 15:58 exists after bar 10:31; it closes at "
       "128.30. The others are missing, every one G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("10:32-15:57", GN), ("15:59", GN)))
b_exec(xrun(T), "E1, S1. " + WK, [bx((-1, "10:31", "128.80", "15:58", "128.30", "scheduled"), 757, "128.79", "128.31",
       "0.473", "358.061", **CARR)], [od("open", -1, 757, "10:30", ("10:31", "128.80"))],
       hold(G, -1, "129.10", first="129.00"), [CAR])
G = [QUIET10, BS, ("15:59", "15:59", ("128.40", "128.60", "128.10", "128.20"), 1)]
f.case("B paper: the last bar kept", NX % "7a" + "short at 10:30, 129.00. Bars 10:30 to 15:58 are missing, G-notrade; bar "
       "15:59 exists and closes at 128.20.", {T: bday(G)}, gaps=gaps_(T, ("10:30-15:58", GN)))
b_paper(r_paper(), "The last regular bar exists: an ordinary scheduled exit, idealised.",
        [((-1, "10:29", "129.00", "15:59", "128.20", "scheduled"), "128.999", "128.201", "0.791", "598.787", "1156.442",
          {})], hold(G, -1, "129.00"), [CAR])
G = XL + [("15:59", "15:59", ("135.90", "136.20", "135.80", "136.10"), 1)]
f.case("B -exec: the last bar kept", NX % "7a" + "long, 135.20. Bars 10:32 to 15:58 are missing, G-notrade; bar 15:59 exists "
       "and closes at 136.10.", {T: bday(G)}, gaps=gaps_(T, ("10:32-15:58", GN)))
b_exec(xrun(T), "E1, S1. The last regular bar exists: an ordinary scheduled exit.",
       [bx((1, "10:31", "135.20", "15:59", "136.10", "scheduled"), 757, "135.21", "136.09", "0.873", "660.861")],
       [od("open", 1, 757, "10:30", ("10:31", "135.20"))], hold(G, 1, "135.60", first="135.00"), [CAR])


def stuck(segs, side, last, first, taus, at):
    """The decisions up to the one that cannot be evaluated, for a paper or an -exec file."""
    ds, ac = hold(segs, side, last, taus, first)
    return ds, ac, dict(undecided(**COMPLETE), position_before=side), at


def with_stop(dec, v_):
    ds, ac, u, at = dec
    out = acted(ds, ac, v_)
    return {T: dict(out, **{at: u})} if at else {T: out}


for cls in (GD, None):
    say_ = "G-data" if cls else "in no class, which counts as a data gap"
    for nm, mp, mx, taus, at in (
            ("the first minute after the entry", "10:30", "10:32", [], "11:00"),
            ("a minute in the middle", "12:10", "12:10", LATER[:3], "12:30"),
            ("a minute after the last decision", "15:45", "15:45", LATER, None),
            ("the last minute", "15:59", "15:59", LATER, None)):
        fl = [DQ] + ([CAR] if taus else [])
        c0, cv = (["decision_bar"], ["decision_bar", "vwap_input"]) if at else (["scheduled_exit"],) * 2
        w = ("The %s decision cannot be evaluated: 1 price cannot be carried across the minute, and VWAP is unknown "
             "in the files that read it." % at).replace("1 price", "a price") if at else \
            "Every decision is taken; the scheduled exit has no price."
        G = [QUIET10, BS]
        f.case("B paper: %s, %s" % (nm, cls or "no class"), NX % "7a" + "short at 10:30, 129.00. Bars 10:30 to 15:59 are "
               "missing. Minute %s is %s, every other one G-notrade." % (mp, say_), {T: bday(G)},
               gaps=gaps_(T, *around("10:30", mp), (mp, cls)))
        dec = stuck(G, -1, "129.00", None, taus, at)
        for sid, n, v_, cx in (("B0-paper", 757, False, c0), ("B1-paper", 757, True, cv), ("B2-paper", 1462, True, cv)):
            t = bopen(-1, n, "10:29", "129.00", True)
            f.run([sid], r_paper(), WD % (mp, say_) + w, [t], {T: bsn([t], fl, status="unpriced", ctx=cx)},
                  with_stop(dec, v_), cell=dict(HOLE, unpriced_own=[T]))
        f.case("B -exec: %s, %s" % (nm, cls or "no class"), NX % "7a" + "long, 135.20. Bars 10:32 to 15:59 are missing. "
               "Minute %s is %s, every other one G-notrade." % (mx, say_), {T: bday(XL)},
               gaps=gaps_(T, *around("10:32", mx), (mx, cls)))
        t = bopen(1, 757, "10:31", "135.20")
        f.run(EXEC, xrun(T), "E1. " + WD % (mx, say_) + w, [t], {T: bsn([t], fl, status="unpriced", ctx=cv)},
              with_stop(stuck(XL, 1, "135.60", "135.00", taus, at), True),
              orders=[od("open", 1, 757, "10:30", ("10:31", "135.20"))], cell=dict(HOLE, unpriced_own=[T]))
for cls, side, segs, mid, gp, w, pp, xx in (
        (GD, 1, XL[:3] + [("10:31", "15:39", "135.20", 1), ("15:41", "15:49", "135.40", 1),
                          ("15:50", "15:50", ("135.40", "135.90", "135.30", "135.80"), 1)], "135.20",
         (("15:40", GD), ("15:51-15:59", GN)),
         "long. Minute 15:40 is missing, G-data. Bars 15:41 to 15:50 exist; bar 15:50 closes at 135.80. Bars 15:51 to 15:59 are "
         "missing, every one G-notrade.",
         ((1, "10:29", "135.00", "15:50", "135.80", "scheduled"), "135.001", "135.799", "0.791", "598.787", "1156.442", CARR),
         ((1, "10:31", "135.20", "15:50", "135.80", "scheduled"), "135.21", "135.79", "0.573", "433.761")),
        (None, -1, XS[:3] + [("10:31", "15:56", "128.80", 1), ("15:58", "15:58", ("128.60", "128.70", "128.20", "128.30"), 1)],
         "128.80", (("15:59", GN),),
         "short. Minute 15:57 is missing, in no class, which counts as a data gap. Bar 15:58, the next, exists and closes at "
         "128.30. Bar 15:59 is missing, G-notrade.",
         ((-1, "10:29", "129.00", "15:58", "128.30", "scheduled"), "128.999", "128.301", "0.691", "523.087", "1010.242", CARR),
         ((-1, "10:31", "128.80", "15:58", "128.30", "scheduled"), "128.79", "128.31", "0.473", "358.061"))):
    f.case("B: a data gap after the last decision and before the latest bar, %s" % (cls or "no class"), "IC-28: " + w,
           {T: bday(segs)}, gaps=gaps_(T, *gp))
    W = ("The gap lies after the last decision (15:30) and before the latest existing bar. Nothing is tested there, and the "
         "later bars are trades that are known, so the latest bar's close is still the last traded price: every minute after it is "
         "G-notrade. Priced, with no data_quality_unresolved. ")
    ds = told(segs, ("10:30", pp[0][2], 0, "open_long" if side == 1 else "open_short"),
              *[(t_, mid, side, "none") for t_ in LATER])
    b_paper(r_paper(), W, [pp], ds)
    b_exec(xrun(T), "E1, S1. " + W, [bx(xx[0], 757, *xx[1:], **CARR)],
           [od("open", side, 757, "10:30", ("10:31", xx[0][2]))], ds)
G = [QUIET10, BL]
f.case("B paper: a halt in force at the close", NX % "7a" + "long at 10:30, 135.00. Bars 10:30 to 13:59 are missing, "
       "G-notrade. A halt begins at 14:00:00 and trading does not resume: 14:00 to 15:59 are G-halt.", {T: bday(G)},
       gaps=gaps_(T, ("10:30-13:59", GN), ("14:00-15:59", GH)), halts=halt_(T, "14:00:00"))
b_paper(r_paper(), WH_, [lambda n: bopen(1, n, "10:29", "135.00", True)], hold(G, 1, "135.00"), [CAR, XU],
        (["scheduled_exit"],) * 2)
f.case("B -exec: a halt in the last minute only", NX % "7a" + "short, 128.80. Bars 10:32 to 15:58 are missing, G-notrade. A "
       "halt begins at 15:59:00 and trading does not resume: 15:59 is G-halt.", {T: bday(XS)},
       gaps=gaps_(T, ("10:32-15:58", GN), ("15:59", GH)), halts=halt_(T, "15:59:00"))
b_exec(xrun(T), "E1. " + WH_, [bopen(-1, 757, "10:31", "128.80")], [od("open", -1, 757, "10:30", ("10:31", "128.80"))],
       hold(XS, -1, "129.10", first="129.00"), [CAR, XU], ["scheduled_exit"])
G = XL[:3] + [("10:31", "12:43", "135.20", 1), ("12:44", "12:44", ("135.20", "135.60", "135.10", "135.50"), 1)]
D91 = told(G, ("10:30", "135.00", 0, "open_long"), *[(t_, "135.20", 1, "none") for t_ in LATER[:4]],
           *[(t_, "135.50", 1, "none", [CAR]) for t_ in LATER[4:]])
OL = [od("open", 1, 757, "10:30", ("10:31", "135.20"))]
W = "long. Bar 12:44 closes at 135.50 and nothing trades after it: bars 12:45 to 15:59 are missing. "
f.case("B: %s, bars after the entry" % PART, P91 + W + H91 + "Minutes 12:45 to 15:58 are G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("12:45-15:59", GN)), halts=halt_(T, "15:59:30"))
b_paper(r_paper(), W91, [((1, "10:29", "135.00", "12:44", "135.50", "scheduled"), "135.001", "135.499", "0.491", "371.687",
                          "717.842", CARR)], D91, [CAR])
b_exec(xrun(T), "E1, S1. " + W91, [bx((1, "10:31", "135.20", "12:44", "135.50", "scheduled"), 757, "135.21", "135.49", "0.273",
       "206.661", **CARR)], OL, D91, [CAR])
f.case("B: %s, bars after the entry" % WHOLE, W + H59 + "Minutes 12:45 to 15:58 are G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("12:45-15:58", GN), ("15:59", GH)), halts=halt_(T, "15:59:00"))
b_paper(r_paper(), WH1, [lambda n: bopen(1, n, "10:29", "135.00", True)], D91, [CAR, XU], (["scheduled_exit"],) * 2)
b_exec(xrun(T), "E1. " + WH1, [bopen(1, 757, "10:31", "135.20")], OL, D91, [CAR, XU], ["scheduled_exit"])
G = [QUIET10, BS]
W = "short at 10:30, entry at the close of bar 10:29, 129.00. Nothing trades after it: bars 10:30 to 15:59 are missing. "
f.case("B paper: %s, no bar after 10:29" % PART, P91 + W + H91 + "Minutes 10:30 to 15:58 are G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("10:30-15:59", GN)), halts=halt_(T, "15:59:30"))
b_paper(r_paper(), W91 + W7X + ONE, [((-1, "10:29", "129.00", "10:29", "129.00", "scheduled"), "128.999", "129.001", "-0.009",
                                      "-6.813", "-13.158", CARR)], hold(G, -1, "129.00"), [CAR])
f.case("B paper: %s, no bar after 10:29" % WHOLE, W + H59 + "Minutes 10:30 to 15:58 are G-notrade.", {T: bday(G)},
       gaps=gaps_(T, ("10:30-15:58", GN), ("15:59", GH)), halts=halt_(T, "15:59:00"))
b_paper(r_paper(), WH_, [lambda n: bopen(-1, n, "10:29", "129.00", True)], hold(G, -1, "129.00"), [CAR, XU],
        (["scheduled_exit"],) * 2)
f.case("B: %s, no bar after 10:31" % PART, P91 + "The bars of the case \"B -exec: a halt in the last minute only\", short, whose "
       "last minute is G-halt. Bar 10:31 closes at 129.10. " + H91 + "Minutes 10:32 to 15:58 are G-notrade.", {T: bday(XS)},
       gaps=gaps_(T, ("10:32-15:59", GN)), halts=halt_(T, "15:59:30"))
D91 = hold(XS, -1, "129.10", first="129.00")
b_exec(xrun(T), "E1, S1. " + W91 + W7X, [bx(SL, 757, "128.79", "129.11", "-0.327", "-247.539", **CARR)],
       [od("open", -1, 757, "10:30", ("10:31", "128.80"))], D91, [CAR])
b_paper(r_paper(), W91 + "The paper entry is bar 10:29, so the exit lies in a later bar.",
        [((-1, "10:29", "129.00", "10:31", "129.10", "scheduled"), "128.999", "129.101", "-0.109", "-82.513", "-159.358",
          CARR)], D91, [CAR])
G = end_day("135.00", ("15:58", "15:58", ("135.20", "135.70", "135.10", "135.60"), 1),
            ("15:59", "15:59", ("135.70", "136.00", "135.50", "135.90"), 1))
f.case("B: an extended fill one bar before the last, no trade", NX % "7b" + "long. Bar 15:28 closes at 135.00. Bars 15:29 to "
       "15:57 are missing, G-notrade. Bar 15:58 opens at 135.20 and closes at 135.60; bar 15:59 closes at 135.90.",
       {T: bday(G)}, gaps=gaps_(T, ("15:29-15:57", GN)))
R8 = (1, "15:58", "135.20", "15:59", "135.90", "scheduled")
b_paper(r_paper(**SGN), "SG-nextbar. " + W58, [(R8, "135.201", "135.899", "0.691", "523.087", "1010.242", LATE)],
        at1530(G, "135.00", 1), [CAR])
b_exec(xrun(T, **SGN), "E1, S1, SG-nextbar. " + W58, [bx(R8, 757, "135.21", "135.89", "0.673", "509.461")],
       [late(1, 757, "15:58", "135.20")], at1530(G, "135.00", 1), [CAR])
G = RE_S[:3] + [("15:58", "15:58", ("128.80", "128.90", "128.20", "128.30"), 1),
                ("15:59", "15:59", ("128.20", "128.30", "127.90", "128.00"), 1)]
f.case("B -exec: an extended fill one bar before the last, a halt", NX % "7b" + "short. A halt from 15:30:30 to 15:58:00. Bars "
       "15:31 to 15:57 are missing, G-halt. Bar 15:58 opens at 128.80 and closes at 128.30; bar 15:59 closes at 128.00.",
       {T: bday(G)}, gaps=gaps_(T, ("15:31-15:57", GH)), halts=halt_(T, "15:30:30", "15:58:00"))
b_exec(xrun(T, **SGR), "E1, S1, SG-reopen. " + W58,
       [bx((-1, "15:58", "128.80", "15:59", "128.00", "scheduled"), 757, "128.79", "128.01", "0.773", "585.161")],
       [late(-1, 757, "15:58", "128.80", gap=GH, life="SG-reopen")], at1530(G, "129.00", -1, ()))
f.case("B: the gap of 7b under F-AX3, no trade", NX % "7b" + "the day of S-14, long.", {T: bday(END_L)},
       gaps=gaps_(T, ("15:29-15:58", GN)))
W = "The rule of record: the order expires after one minute without a print, zero return. Bar 15:59 is not used. "
DX = at1530(END_L, "135.00", 1, (CAR, EXP))
b_paper(r_paper(), W, [], DX, [CAR, EXP])
b_exec(xrun(T), W, [], [od("open", 1, 757, "15:30", outcome="expired", gap=GN)], DX, [CAR, EXP])
f.case("B -exec: the gap of 7b under F-AX3, a halt", NX % "7b" + "the day of S-14, short.", {T: bday(RE_S)},
       gaps=gaps_(T, ("15:31-15:58", GH)), halts=halt_(T, "15:30:30", "15:59:00"))
b_exec(xrun(T), "The rule of record: sent, no print in its lifetime, no recorded return. Bar 15:59 is not used.", [],
       [od("open", -1, 757, "15:30", outcome="unobservable", gap=GH)], at1530(RE_S, "129.00", -1, (XU,)), [XU],
       ["fill_reference"])
f.case("B paper: the gap of 7b, a halt", NX % "7b" + "long. Bar 15:28 closes at 135.00. A halt runs from 15:29:00 to 15:59:00; "
       "bars 15:29 to 15:58 are missing, G-halt.", {T: bday(END_L)}, gaps=gaps_(T, ("15:29-15:58", GH)),
       halts=halt_(T, "15:29:00", "15:59:00"))
WR = ("The missing bar is both the decision bar and the fill reference, so the halt is known (IC-20): the opening order is "
      "not sent, zero return. SG-reopen has no order to extend, so no case of IC-83 arises in a paper file under it. ")
b_paper(r_paper(**SGR), WR, [], at1530(END_L, "135.00", 1, (CAR, NOH)), [CAR, NOH])
f.case("7c day under F-AX3: a stop exit", NX % "7c" + "the first 7c day of S-14.", {T: bday(C_L)},
       gaps=gaps_(T, ("10:29-10:58", GN)))
W = "The rule of record: the 10:30 order expires. At 11:00 the file is flat and 133.00 is inside the band: no trade. "
DX = told(C_L, ("10:30", "135.00", 0, "open_long", [CAR, EXP]), ("11:00", "133.00", 0, "none"),
          ("11:30", "133.10", 0, "none"))
b_paper(r_paper(), W, [], DX, [CAR, EXP])
b_exec(xrun(T), W, [], [od("open", 1, 757, "10:30", outcome="expired", gap=GN)], DX, [CAR, EXP])
f.case("7c day under F-AX3: a reversal", NX % "7c" + "the second 7c day of S-14.", {T: bday(C_S)},
       gaps=gaps_(T, ("10:29-11:28", GN)))
W = ("The rule of record: the 10:30 order expires. At 11:00 the file is flat, carries 129.00 and opens again: that order "
     "expires as well. At 11:30, still flat, 135.00 is above the band: long, held to the last close. ")
DX = told(C_S, ("10:30", "129.00", 0, "open_short", [CAR, EXP]), ("11:00", "129.00", 0, "open_short", [CAR, EXP]),
          ("11:30", "135.00", 0, "open_long"), ("12:00", "135.30", 1, "none"))
b_paper(r_paper(), W, [((1, "11:29", "135.00", "15:59", "135.60", "scheduled"), "135.001", "135.599", "0.591", "447.387",
                        "864.042", {})], DX, [CAR, EXP])
b_exec(xrun(T), W, [bx((1, "11:31", "135.30", "15:59", "135.60", "scheduled"), 757, "135.31", "135.59", "0.273",
       "206.661")], [od("open", -1, 757, "10:30", outcome="expired", gap=GN),
                     od("open", -1, 757, "11:00", outcome="expired", gap=GN),
                     od("open", 1, 757, "11:30", ("11:31", "135.30"))], DX, [CAR, EXP])
f.case("B paper: the gap of 7c, a halt", NX % "7c" + "long. The first 7c day with a halt from 10:29:00 to 10:59:00; bars 10:29 "
       "to 10:58 are missing, G-halt.", {T: bday(C_L)}, gaps=gaps_(T, ("10:29-10:58", GH)),
       halts=halt_(T, "10:29:00", "10:59:00"))
b_paper(r_paper(**SGR), WR, [], told(C_L, ("10:30", "135.00", 0, "open_long", [CAR, NOH]), ("11:00", "133.00", 0, "none")),
        [CAR, NOH])
G = [Q58, ("10:28", "10:28", "135.00", 1), ("10:58", "10:58", ("134.80", "134.90", "134.50", "134.60"), 1),
     ("10:59", "10:59", ("134.50", "134.60", "132.90", "133.00"), 1), ("11:00", "15:58", "133.10", 1),
     ("15:59", "15:59", "133.40", 1)]
f.case("B paper: an extended fill one bar before the decision bar", NX % "7c" + "long. Bars 10:29 to 10:57 are missing, "
       "G-notrade. Bar 10:58 opens at 134.80; bar 10:59 closes at 133.00.", {T: bday(G)},
       gaps=gaps_(T, ("10:29-10:57", GN)))
b_paper(r_paper(**SGN), "SG-nextbar: filled at the open of bar 10:58. The 11:00 decision closes at the close of bar 10:59, a "
        "later bar. B0-paper holds to the last close.",
        [((1, "10:58", "134.80", "10:59", "133.00", "signal"), "134.801", "132.999", "-1.809", "-1369.413", "-2644.758",
          LATE)], told(G, OPL_, ("11:00", "133.00", 1, "close"), ("11:30", "133.10", 0, "none")), [CAR],
        b0=([((1, "10:58", "134.80", "15:59", "133.40", "scheduled"), "134.801", "133.399", "-1.409", "-1066.613", None,
              LATE)], told(G, OPL_, ("11:00", "133.00", 1, "none"), ("11:30", "133.10", 1, "none"))))
G = [Q58, ("10:28", "10:28", "135.00", 1), ("11:00", "11:00", ("134.80", "134.90", "132.90", "133.00"), 1),
     ("11:01", "15:58", "133.10", 1), ("15:59", "15:59", "133.40", 1)]
f.case("B paper: an extended fill in the bar after the decision", NX % "7c" + "long. Bars 10:29 to 10:59 are missing, "
       "G-notrade. Bar 11:00 opens at 134.80 and closes at 133.00.", {T: bday(G)}, gaps=gaps_(T, ("10:29-10:59", GN)))
b_paper(r_paper(**SGN), "SG-nextbar: at 11:00 the order is still working, because its fill bar starts at 11:00 (IC-26). It "
        "fills at the open of bar 11:00. The next decision, 11:30, closes at the close of bar 11:29. B0-paper holds to the "
        "last close.",
        [((1, "11:00", "134.80", "11:29", "133.10", "signal"), "134.801", "133.099", "-1.709", "-1293.713", "-2498.558",
          LATE)], told(G, OPL_, ("11:00", "135.00", 0, "working", [CAR]), ("11:30", "133.10", 1, "close")), [CAR],
        b0=([((1, "11:00", "134.80", "15:59", "133.40", "scheduled"), "134.801", "133.399", "-1.409", "-1066.613", None,
              LATE)], told(G, OPL_, ("11:00", "135.00", 0, "working", [CAR]), ("11:30", "133.10", 1, "none"))))
# IC-91, the second half: the bar of the last minute exists
H92 = ("A halt begins at 15:59:30 and trading does not resume. Something printed in that minute before it, so bar 15:59 exists and "
       "no minute is missing. ")
W92 = ("The bar of the last minute exists, so no row of the table for a missing last bar is reached (IC-91): the ordinary scheduled "
       "exit, at that bar's close. The halt in force at the close changes nothing. ")
WITH = "a halt that begins inside the last minute, with a bar for it"
L59, S59 = ("100.90", "101.30", "100.80", "101.00"), ("99.00", "99.20", "98.60", "98.80")
f.acase("A: long, " + WITH, P91 + "Long. " + H92 + "The bar opens at 100.90 and closes at 101.00.",
        {A2: aday(AL, OUT3[:3], {"15:59": L59})}, halts=halt_(A2, "15:59:30"))
a_exec(ra(), "E1, S1. " + W92 + "Flagged scheduled_exit_approx only. 200 = 250/1.25.",
       [ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99", "0.373", "74.6", "s_out",
           flags=[APX])], 1, [oa(1, EB, "100.60")])
a_paper(W92 + "A paper file carries no flag. 166 = floor(250/1.50).", [ap((1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "100.50",
        "101.00", "0.499", "82.834")], 1, "100.50")
f.acase("A: short, " + WITH, P91 + "Short. " + H92 + "The bar opens at 99.00 and closes at 98.80.",
        {A2: aday(AS, SH35 + [("09:36", "09:36", "99.40"), ("09:37", "15:58", "99.30")], {"15:59": S59})},
        halts=halt_(A2, "15:59:30"))
a_exec(ra(), "E1, S1. " + W92 + "Flagged scheduled_exit_approx only. 200 = 250/1.25.",
       [ax((-1, 200, "101.00", "99.40", "15:59", "98.80", "scheduled", None), "99.39", "98.81", "0.573", "114.6", "s_out",
           flags=[APX])], -1, [oa(-1, EB, "99.40")])
a_paper(W92 + "A paper file carries no flag. 166 = floor(250/1.50).", [ap((-1, 166, "101.00", "99.50", "15:59", "98.80", "scheduled", None), "99.50",
        "98.80", "0.699", "116.034")], -1, "99.50")
for side, wd, G, px, at, lits in (
        (1, "long", XL[:3] + [("10:31", "15:58", "135.20", 1), ("15:59", "15:59", ("135.90", "136.30", "135.80", "136.00"), 1)],
         ("135.00", "135.20", "136.00"), "opens at 135.90 and closes at 136.00",
         (("135.001", "135.999", "0.991", "750.187", "1448.842"), ("135.21", "135.99", "0.773", "585.161"))),
        (-1, "short", XS[:3] + [("10:31", "15:58", "128.80", 1), ("15:59", "15:59", ("128.10", "128.20", "127.70", "128.00"), 1)],
         ("129.00", "128.80", "128.00"), "opens at 128.10 and closes at 128.00",
         (("128.999", "128.001", "0.991", "750.187", "1448.842"), ("128.79", "128.01", "0.773", "585.161")))):
    f.case("B: %s, " % wd + WITH, P91 + "%s at 10:30. " % wd.capitalize() + H92 + "The bar %s." % at, {T: bday(G)},
           halts=halt_(T, "15:59:30"))
    D91 = told(G, ("10:30", px[0], 0, "open_" + wd), *[(t_, px[1], side, "none") for t_ in LATER])
    b_paper(r_paper(), W92 + "A paper file carries no flag. The share counts are those of the standard day: %s; in B2-paper %s."
            % (N_STD["tP"], N_STD["tP2"]),
            [((side, "10:29", px[0], "15:59", px[2], "scheduled"),) + lits[0] + ({},)], D91)
    b_exec(xrun(T), "E1, S1. " + W92 + "Flagged scheduled_exit_approx only. 757 = floor(100000/132); cap_d = 1.00 in B2-exec.",
           [bx((side, "10:31", px[1], "15:59", px[2], "scheduled"), 757, *lits[1])],
           [od("open", side, 757, "10:30", ("10:31", px[1]))], D91)
f.na(NB, NA7 % ("notebook file", "the rows present"))
f.na(CODE, NA7 % ("code file", "the rows present, with no order lifetime (SPEC 4.10)"))

# ================================================================ S-16

f = fixture("S-16", "account_risk, entry_participation and exit_participation")


def fig(t, risk=None, ein=None, eout=None, cost=S1, A=25000):
    """The three figures of IC-90 on a trade, as stated. The volumes are checked in audit()."""
    if risk is not None:
        assert F(risk) == t["shares"] * (t["R_real"] + F(cost[0]) + F(cost[2]) + 2 * F(cost[3])) / A
    t.update(account_risk=None if risk is None else F(risk),
             entry_participation=None if ein is None else F(ein),
             exit_participation=None if eout is None else F(eout))
    t["_why"] += " [account_risk %s, participation %s in, %s out]" % (risk, ein, eout)
    return t


W16 = "account_risk = N x (R_real + s_in + s_stop + 2c)/A: "
f.acase("A: long, stopped out", "Entry 100.60 at bar 09:36, volume 800; stop 99.00, hit in bar 11:00, volume 3,200. Bar "
        "09:35, the entry of the other files, has volume 1,000.",
        {A2: aday(AL, [("09:35", "09:35", "100.50"), ("09:37", "10:59", "100.70"), ("11:01", "15:58", "100.90"),
                       ("15:59", "15:59", "101.00")],
                  {"09:36": ("100.60", "100.60", "100.60", "100.60", 800),
                   "11:00": ("100.70", "100.70", "98.80", "99.40", 3200)})})
r = (1, 200, "99.00", "100.60", "11:00", "99.00", "stop", LVL)
t = fig(ax(r, "100.61", "98.99", "-1.627", "-325.4", "s_stop"), "0.013016", "0.25", "0.0625")
f.run(A_EXEC, ra(), "E1, S1. " + W16 + "200 x (1.60 + 0.01 + 0.01 + 0.007)/25000 = 0.013016, above the planned 0.01, because "
      "the entry lies 0.35 above P_ref and the costs count. Participation 200/800 and 200/3200.", [t],
      {A2: asn([t], 1, "99.00", "100.25", "risk")})
t = fig(ax(r, "100.63", "98.95", "-1.682", "-336.4", "s_stop", cost=FOUR), "0.013456", "0.25", "0.0625", cost=FOUR)
f.run(A_EXEC, ra(**RUN_FOUR), "Four different costs: 200 x (1.60 + 0.03 + 0.05 + 0.002)/25000 = 0.013456. s_out has no part "
      "in it.", [t], {A2: asn([t], 1, "99.00", "100.25", "risk")})
r = (1, 166, "99.00", "100.50", "11:00", "99.00", "stop", LVL)
t = fig(ap(r, "100.50", "99.00", "-1.501", "-249.166"))
f.run(A_PAPER, rp(), "A paper file: the three fields are null.", [t], {A2: asn([t], 1, "99.00", "100.50", "risk")})
for n in NB:
    t = fig(an(n, r, "99.0", S10R, -1.5, -249.166))
    f.run([n], {}, "A notebook file: the three fields are null.", [t], {A1: NB1, A2: nsn([t], 1)})
f.acase("A: short, scheduled exit, three entry levels", "Stop 101.00. Bar 09:35: open 99.50, volume 1,600. Bar 09:36: 99.30, "
        "640. Bar 09:37: 99.20, 500. Bar 15:59: 98.80, 5,000.",
        {A2: aday(AS, [("09:35", "09:35", "99.50", 1600), ("09:36", "09:36", "99.30", 640), ("09:37", "09:37", "99.20", 500),
                       ("09:38", "15:58", "99.10"), ("15:59", "15:59", "98.80", 5000)])})
for lv, eb, e, lits, risk, pt in (
        ("E0", "09:35", "99.50", ("99.49", "98.81", "0.673", "134.6"), "0.012216", "0.125"),
        ("E1", "09:36", "99.30", ("99.29", "98.81", "0.473", "94.6"), "0.013816", "0.3125"),
        ("E2", "09:37", "99.20", ("99.19", "98.81", "0.373", "74.6"), "0.014616", "0.4")):
    t = fig(ax((-1, 200, "101.00", e, "15:59", "98.80", "scheduled", None), *lits, leg="s_out", flags=[APX], eb=eb, lvl=lv),
            risk, pt, "0.04")
    f.run(A_EXEC, ra(lvl=lv), "%s, S1. R_real = 101.00 - %s. The volume is that of the bar whose open is used, %s. s_stop "
          "counts although the exit is scheduled." % (lv, e, eb), [t], {A2: asn([t], -1, "101.00", "99.75", "risk")})
f.acase("A: a size set by the cap, a target", "P_ref 100.00, stop 99.01: the risk term is 252.5, the cap term 250. Entry 100.10 "
        "at bar 09:36, volume 2,000; target 100.10 + 10 x 1.09 = 111.00, traded through in bar 11:00, volume 500.",
        {A2: aday(rng("99.50", "100.20", "99.01", "100.00"),
                  [("09:35", "09:35", "100.05"), ("09:36", "09:36", "100.10", 2000), ("09:37", "10:59", "100.30"),
                   ("11:01", "15:59", "109.00")], {"11:00": ("105.00", "111.01", "104.00", "110.00", 500)})})
t = fig(ax((1, 250, "99.01", "100.10", "11:00", "111.00", "target", None), "100.11", "111.00", "10.883", "2720.75", "none",
           flags=[CB]), "0.01117", "0.125", "0.5")
f.run(A_EXEC, ra(), "E1, S1, M-1x. " + W16 + "250 x (1.09 + 0.027)/25000 = 0.01117, with the shares sent and not the 252 of the "
      "risk term.", [t], {A2: asn([t], 1, "99.01", "100.00", "cap")})
f.acase("A: a fill beyond the stop", "Bar 09:36 opens at 98.90, below the stop 99.00, volume 400. Bar 09:37 opens at 99.25, "
        "volume 250.",
        {A2: aday(AL, [("09:35", "09:35", "100.50"), ("09:37", "09:37", "99.25", 250), ("09:38", "15:59", "100.90")],
                  {"09:36": ("98.90", "99.30", "98.60", "99.20", 400)})})
t = fig(ax((1, 200, "99.00", "98.90", "09:37", "99.25", "through_stop", "next_bar_open_scenario"), "98.91", "99.24", "0.323",
           "64.6", "s_stop", flags=THRU, xc=CBS, adv=("98.60", "98.59", "-65.4")), "-0.000584", "0.5", "0.8")
f.run(A_EXEC, ra(), "E1, S1. The same expression, with R_real = -0.10: 200 x (-0.10 + 0.027)/25000 = -0.000584. It does not "
      "describe the exit that is modelled. Participation 200/400 and 200/250.", [t],
      {A2: asn([t], 1, "99.00", "100.25", "risk")})
P93 = "IC-93, built as the formula stands and not approved by the user. "
for side, five, stop, pref, o36, b36, b37, lits, advs, risk in (
        (1, AL, "99.00", "100.25", "98.90", ("98.90", "99.30", "98.90", "99.20"),
         (("99.25", "99.40", "99.10", "99.30"), ("98.90", "99.10", "98.80", "99.05"), ("98.70", "98.85", "98.50", "98.60")),
         (("98.91", "99.24", "0.323", "64.6"), ("98.91", "98.89", "-0.027", "-5.4"), ("98.91", "98.69", "-0.227", "-45.4")),
         (("98.90", "98.89", "-5.4"), ("98.90", "98.89", "-5.4"), ("98.70", "98.69", "-45.4")), "-0.000584"),
        (-1, AS, "101.00", "99.75", "101.10", ("101.10", "101.10", "100.70", "100.80"),
         (("100.80", "100.95", "100.60", "100.70"), ("101.10", "101.20", "100.90", "101.00"),
          ("101.40", "101.60", "101.30", "101.50")),
         (("101.09", "100.81", "0.273", "54.6"), ("101.09", "101.11", "-0.027", "-5.4"), ("101.09", "101.41", "-0.327", "-65.4")),
         (("101.10", "101.11", "-5.4"), ("101.10", "101.11", "-5.4"), ("101.40", "101.41", "-65.4")), "-0.000584")):
    L_, m_ = ("long", "low") if side == 1 else ("short", "high")
    for wd, bar_, lit, adv, tail in zip(("better", "equal", "worse"), b37, lits, advs, (
            "SX-adv is the open of the fill bar, the entry's own print. ",
            "Both terms are the same price, and so are SX-adv and SX-next. ",
            "SX-adv is the next open, as SX-next is. ")):
        f.acase("A: a %s fill beyond the stop at the bar's own %s, next open %s" % (L_, m_, wd), P93 + "Stop %s. Bar 09:36 opens at "
                "%s, which is its own %s, volume 800. Bar 09:37 opens at %s, volume 500." % (stop, o36, m_, bar_[0]),
                {A2: aday(five, [("09:35", "09:35", "100.50" if side == 1 else "99.50"),
                                 ("09:38", "15:59", "100.90" if side == 1 else "99.10")],
                          {"09:36": b36 + (800,), "09:37": bar_ + (500,)})})
        t = fig(ax((side, 200, stop, o36, "09:37", bar_[0], "through_stop", "next_bar_open_scenario"), *lit, leg="s_stop",
                   flags=THRU, xc=CBS, adv=adv), risk, "0.25", "0.4")
        f.run(A_EXEC, ra(), "E1, S1. 200 = 250/1.25. SX-next, the result of record: the open of bar 09:37. SX-adv: %s(%s, %s) = %s. " % (
            "min" if side == 1 else "max", o36, bar_[0], adv[0]) + tail + "R_real = -0.10; 200 x (-0.10 + 0.027)/25000 = "
            "-0.000584. Participation 200/800 and 200/500.", [t], {A2: asn([t], side, stop, pref, "risk")},
            orders=[oa(side, EB, o36), od_stop(side, 200, "09:36:02", "09:37", bar_[0])])
f.acase("A: an entry without a recorded exit, then unknown equity", "Session 2: long, bar 09:36 at 100.60 with volume 800; minute "
        "10:15 is missing, G-data. Session 3: the same, held to the close.",
        {A2: aday(AL, [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60", 800), ("09:37", "15:59", "100.70")],
                  omit=["10:15"]),
         A3: aday(AL, [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60", 800), ("09:37", "15:58", "100.70"),
                       ("15:59", "15:59", "101.00", 5000)])}, cal=3, gaps=[[A2, "10:15", GD]])
t = fig(a_open((1, 200, "99.00", "100.60")), "0.013016", "0.25")
u = fig(ax((1, None, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99", "0.373", None, "s_out",
           date=A3, flags=[APX]))
f.run(A_EXEC, ra(), "Session 2 has no recorded return. Its trade has the two figures that are formed at the entry, and no exit "
      "participation. Session 3 is read with unknown equity: no share count, so all three are null.", [t, u],
      {A2: asn([t], 1, "99.00", "100.25", "risk", flags=[DQ], status="unpriced", ctx=["open_position"]),
       A3: asn([u], 1, "99.00", "100.25", "risk", A=None, eq="unknown", flags=["equity_unknown"], status="unpriced")})
f.acase("A: an extended entry and a carried exit", "Bars 09:36 to 09:40 are missing, G-notrade. Bar 09:41 opens at 100.70, volume "
        "1,250. Bar 15:52 closes at 100.75, volume 160. Bars 15:53 to 15:59 are missing, G-notrade.",
        {A2: aday(AL, [("09:35", "09:35", "100.50"), ("09:42", "15:51", "100.90")],
                  {"09:41": ("100.70", "100.90", "100.40", "100.80", 1250),
                   "15:52": ("100.85", "100.95", "100.60", "100.75", 160)})},
        gaps=gaps_(A2, ("09:36-09:40", GN), ("15:53-15:59", GN)))
t = fig(ax((1, 200, "99.00", "100.70", "15:52", "100.75", "scheduled", None), "100.71", "100.74", "0.023", "4.6", "s_out",
           flags=[CN, SC], xc=CBS, eb="09:41"), "0.013816", "0.16", "1.25")
f.run(A_EXEC, ra(**SGN), "E1, S1, SG-nextbar. The volumes are those of the bars that give the prices: 200/1250 in bar 09:41 and "
      "200/160 in bar 15:52. A participation can be above 1; nothing reads it.", [t],
      {A2: asn([t], 1, "99.00", "100.25", "risk")},
      orders=[oa(1, "09:41", "100.70", gap=GN, life="SG-nextbar", expiry="09:42:00")])

f.case("B: a reversal and a scheduled exit", "Long at 10:30, reversed at 11:30, held to the close. The day of S-11 with other "
       "volumes: bar 10:30 2,000; 10:31 5,000; 11:30 1,600; 11:31 4,000; 15:59 8,000.",
       {T: day(("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1), ("10:30", "10:30", "135.10", 2000),
               ("10:31", "10:31", "135.20", 5000), ("10:32", "11:28", "135.20", 1), ("11:29", "11:29", "129.00", 1),
               ("11:30", "11:30", "128.90", 1600), ("11:31", "11:31", "128.80", 4000), ("11:32", "15:58", "128.80", 1),
               ("15:59", "15:59", "128.00", 8000))})
W = ("account_risk is null in a Strategy B file: it has no stop at the entry. Both halves of the reversal use bar %s; its "
     "volume serves the exit and the next entry. ")
for specs, run, ns, rows, lits, pts, w in (
        (EXEC, xrun(T), (757, 757), (RL1, RS1),
         (("135.21", "128.79", "-6.427", "-4865.239"), ("128.79", "128.01", "0.773", "585.161")),
         (("0.1514", "0.18925"), ("0.18925", "0.094625")), "E1, S1. " + W % "11:31"),
        (X2, xrun(T, margin=None, test={"cap": {"long": "1.50", "short": "1.20"}}), (1136, 909), (RL1, RS1),
         (("135.21", "128.79", "-6.427", "-7301.072"), ("128.79", "128.01", "0.773", "702.657")),
         (("0.2272", "0.284"), ("0.22725", "0.113625")),
         "E1, S1, cap 1.50 long and 1.20 short as a test input: 1136 = floor(150000/132), 909 = floor(120000/132). The two "
         "halves have different sizes, so one bar gives two participations: 1136/4000 for the exit, 909/4000 for the entry. ")):
    tr = [fig(bx(r_, n, *l), None, *p) for r_, n, l, p in zip(rows, ns, lits, pts)]
    f.run(specs, run, w, tr, {T: bsn(tr)})
tr = [fig(bx((1, "10:30", "135.10", "11:30", "128.90", "signal"), 757, "135.11", "128.89", "-6.227", "-4713.839", lvl="E0"),
          None, "0.3785", "0.473125"),
      fig(bx((-1, "11:30", "128.90", "15:59", "128.00", "scheduled"), 757, "128.89", "128.01", "0.873", "660.861", lvl="E0"),
          None, "0.473125", "0.094625")]
f.run(EXEC, xrun(T, lvl="E0"), "E0, S1. " + W % "11:30", tr, {T: bsn(tr)})
PL1, PS1 = (1, "10:29", "135.00", "11:29", "129.00", "signal"), (-1, "11:29", "129.00", "15:59", "128.00", "scheduled")
for specs, n, n1, n2 in ((PAPER[:2], 757, "-4548.813", "750.187"), (["B2-paper"], 1462, "-8785.158", "1448.842")):
    tr = [fig(bp(PL1, n, "135.001", "128.999", "-6.009", n1)), fig(bp(PS1, n, "128.999", "128.001", "0.991", n2))]
    f.run(specs, r_paper(), "A paper file: the three fields are null.", tr, {T: bsn(tr)})
for specs, k_, n1, n2 in ((CODE[:2], 758, "-4553.306", "752.694"), ([CODE[2]], 1292, "-7761.044", "1282.956"),
                          ([CODE[3]], 1307, "-7851.149", "1297.851")):
    tr = [fig(bc(PL1, k_, n1)), fig(bc(PS1, k_, n2))]
    f.run(specs, {}, "A code file: the three fields are null.", tr)

# ================================================================ S-17

f = fixture("S-17", "The cell: band_vwap, flag_sessions, ann_return and mean_ret_252")
SEVEN = ("total_return", "ann_return", "mean_ret", "mean_ret_252", "ann_vol", "sharpe", "max_drawdown")
ZR, VERIF = "no_order_zero_risk", "no_trade_opening_verified"


def cell7(lits, rets, fre=False):
    """The seven stated figures against plain arithmetic on the stated returns."""
    rets, n, eq = [F(x) for x in rets], len(rets), [F(1)]
    for x in rets:
        eq.append(eq[-1] + x if fre else eq[-1] * (1 + x))
    m, y = sum(rets) / n, Decimal(252).sqrt()
    dev = sum((x - m) ** 2 for x in rets)
    sd = dec_(dev / (n - 1)).sqrt() if dev else None
    grow = None if fre or eq[-1] <= 0 else dec_(eq[-1]) ** (Decimal(252) / n) - 1
    if grow is not None and grow > Decimal(sys.float_info.max):
        grow = None                                               # no double holds it (IC-90)
    fall = max(1 - x / max(eq[:i + 1]) for i, x in enumerate(eq))
    for v, x in zip(lits, (eq[-1] - 1, grow, m, 252 * m, None if sd is None else sd * y,
                           None if sd is None else dec_(m) / sd * y, fall)):
        if x is None or v is None:
            assert x is v, (v, x)
        else:
            assert abs(float(x) - v) < 1e-12 * max(1, abs(v)), (v, float(x))
    return dict(zip(SEVEN, lits))


def cel(cls, n, bad=0, own=(), eqo=(), since=None, fl=None, bv=None, warm=0, head=None, desc=None, low=None, high=None):
    return {"class": cls, "n_sessions": n, "n_priced": n - bad, "n_unpriced": bad, "n_warmup": warm, "unpriced_own": list(own),
            "unpriced_equity_only": list(eqo), "equity_unknown_from": since, "recovered": [], "headline": head,
            "descriptive": desc, "or_low": low, "or_high": high, "band_vwap": bv, "flag_sessions": fl or {}}


def pair(above, below):
    return {"above_band_below_vwap": above, "below_band_above_vwap": below}


C128 = with_close(STD, d16="128.00")
N128 = counts("128.00", C128, P=781, P2=1408, X2=781, C=781, CP2=1332, CM2=1251)
S = [("09:30", "09:30", "128.00", 1000), ("09:31", "09:31", "134.00", 1000), ("09:32", "09:58", "131.00", 100),
     ("09:59", "09:59", "132.00", 1), ("10:00", "10:00", "130.00", 1), ("10:01", "10:58", "131.00", 100),
     ("10:59", "10:59", "130.50", 1), ("11:00", "11:28", "131.00", 100), ("11:29", "11:29", "130.00", 1),
     ("11:30", "11:58", "131.00", 100), ("11:59", "11:59", "130.20", 1), ("12:00", "12:28", "131.00", 100),
     ("12:29", "12:29", "128.50", 1), ("12:30", "12:30", "120.00", 33600), ("12:31", "12:31", "120.28", 10),
     ("12:32", "12:58", "124.00", 100), ("12:59", "12:59", "125.00", 1), ("13:00", "13:00", "123.00", 1),
     ("13:01", "13:58", "124.00", 100), ("13:59", "13:59", "126.00", 1), ("14:00", "14:28", "124.00", 100),
     ("14:29", "14:29", "125.50", 1), ("14:30", "14:58", "124.00", 100), ("14:59", "14:59", "125.20", 1),
     ("15:00", "15:28", "124.00", 100), ("15:29", "15:29", "123.50", 1), ("15:30", "15:58", "123.40", 1),
     ("15:59", "15:59", "123.00", 1)]
assert upto(S, "10:30") == 131 and upto(S, "13:00") > 124 and upto(S, "13:30") == 124
PT = [("10:00", "132.00"), ("10:30", "131.00"), ("11:00", "130.50"), ("11:30", "130.00"), ("12:00", "130.20"),
      ("12:30", "128.50"), ("13:00", "125.00"), ("13:30", "124.00"), ("14:00", "126.00"), ("14:30", "125.50"),
      ("15:00", "125.20"), ("15:30", "123.50")]
D128 = {t_: dc(p_, S64, "128.00", "128.00", upto(S, t_)) for t_, p_ in PT}


def walk(*acts):
    """The position before and the action at the twelve decisions, as stated."""
    return {t_: a for (t_, _), a in zip(PT, acts)}


BT = walk((0, "open_long"), (1, "none"), (1, "close"), (0, "none"), (0, "open_long"), (1, "close"), (0, "open_short"),
          (-1, "none"), (-1, "close"), (0, "open_short"), (-1, "close"), (0, "open_short"))
BC = walk((0, "open_long"), (1, "close"), *[(0, "none")] * 9, (0, "open_short"))
B0 = walk((0, "open_long"), *[(1, "none")] * 5, (1, "reverse_to_short"), *[(-1, "none")] * 5)
f.case("B: band_vwap on both sides, with ties", "O = PC = 128, UB = 130.00, LB = 126.00. Above the band and below VWAP: 11:00 "
       "(130.50) and 12:00 (130.20). Below the band and above VWAP: 13:00 (125.00), 14:30 (125.50), 15:00 (125.20). Ties that "
       "do not count: p = VWAP = 131 above the band at 10:30, p = UB = 130.00 at 11:30, p = VWAP = 124 below the band at "
       "13:30, p = LB = 126.00 at 14:00.", {T: day(*S)}, closes=C128)
W17 = ("Both tests are strict (SPEC 4.2): a tie with VWAP neither counts nor closes, a tie with the band neither counts nor "
       "opens. Counted flat (12:00, 13:00, 14:30) and with a position (11:00, 15:00). ")
R17 = (((1, "09:59", "132.00", "10:59", "130.50", "signal"), "132.001", "130.499", "-1.509", "-1178.529", "-2124.672"),
       ((1, "11:59", "130.20", "12:29", "128.50", "signal"), "130.201", "128.499", "-1.709", "-1334.729", "-2406.272"),
       ((-1, "12:59", "125.00", "13:59", "126.00", "signal"), "124.999", "126.001", "-1.009", "-788.029", "-1420.672"),
       ((-1, "14:29", "125.50", "14:59", "125.20", "signal"), "125.499", "125.201", "0.291", "227.271", "409.728"),
       ((-1, "15:29", "123.50", "15:59", "123.00", "scheduled"), "123.499", "123.001", "0.491", "383.471", "691.328"))
for sid, n, i, tot, lits in (
        ("B1-paper", 781, 4, "-0.02690545", (-0.02690545, -0.9989646906546725, -0.02690545, -6.7801734, None, None,
                                              0.02690545)),
        ("B2-paper", 1408, 5, "-0.0485056", (-0.0485056, -0.9999963828074881, -0.0485056, -12.2234112, None, None,
                                              0.0485056))):
    tr = [bp(r_[0], n, *r_[1:4], net=r_[i]) for r_ in R17]
    assert sum(t["net"] for t in tr) / 100000 == F(tot)
    f.run([sid], r_paper(), W17 + "One session: ann_return is (1 + total) to the power 252, less one.", tr, {T: bsn(tr)},
          {T: acted(D128, BT)}, cell=cel("complete", 1, bv=pair(2, 3), head=cell7(lits, [F(tot)])))
tr = [bp((1, "09:59", "132.00", "12:59", "125.00", "signal"), 781, "132.001", "124.999", "-7.009", "-5474.029"),
      bp((-1, "12:59", "125.00", "15:59", "123.00", "scheduled"), 781, "124.999", "123.001", "1.991", "1554.971")]
f.run(["B0-paper"], r_paper(), "B0-paper reads no VWAP: band_vwap is null, and not a pair of zeros.", tr, {T: bsn(tr)},
      {T: acted(D128, B0, False)}, cell=cel("complete", 1, head=cell7(
          (-0.03919058, -0.9999578703753585, -0.03919058, -9.87602616, None, None, 0.03919058), [F("-0.03919058")])))
LX17 = [bx(r_, 781, *l) for r_, l in (
    ((1, "10:01", "131.00", "11:01", "131.00", "signal"), ("131.01", "130.99", "-0.027", "-21.087")),
    ((1, "12:01", "131.00", "12:31", "120.28", "signal"), ("131.01", "120.27", "-10.747", "-8393.407")),
    ((-1, "13:01", "124.00", "14:01", "124.00", "signal"), ("123.99", "124.01", "-0.027", "-21.087")),
    ((-1, "14:31", "124.00", "15:01", "124.00", "signal"), ("123.99", "124.01", "-0.027", "-21.087")),
    ((-1, "15:31", "123.40", "15:59", "123.00", "scheduled"), ("123.39", "123.01", "0.373", "291.313")))]
f.run([EXEC[0], EXEC[2]], xrun(T), "E1, S1. " + W17 + "The -exec files with the position rule B1-paper take the same decisions.",
      LX17, {T: bsn(LX17)}, {T: acted(D128, BT)}, cell=cel("complete", 1, fl={APX: 1}, bv=pair(2, 3), head=cell7(
          (-0.08165355, -0.9999999995239517, -0.08165355, -20.5766946, None, None, 0.08165355), [F("-0.08165355")])))
LK17 = [bx((1, "10:01", "131.00", "10:31", "131.00", "signal"), 781, "131.01", "130.99", "-0.027", "-21.087"), LX17[4]]
f.run([EXEC[1], EXEC[3]], xrun(T), "E1, S1. The position rule is B1-code: it never opens between the band and VWAP, a tie "
      "included, and band_vwap is null.", LK17, {T: bsn(LK17)}, {T: acted(D128, BC)}, cell=cel(
          "complete", 1, fl={APX: 1}, head=cell7(
              (0.00270226, 0.9739785917236091, 0.00270226, 0.68096952, None, None, 0.0), [F("0.00270226")])))

G17 = [("09:30", "09:30", "128.00", 1000), ("09:31", "09:31", "134.00", 1000), ("09:32", "09:58", "131.00", 100),
       ("09:59", "09:59", "130.50", 1), ("10:00", "10:28", "131.00", 100), ("10:29", "10:29", "127.50", 1),
       ("10:30", "15:58", "127.00", 100), ("15:59", "15:59", "128.00", 100)]
G18 = [("09:30", "09:30", "128.00", 1000), ("09:31", "09:31", "120.00", 1000), ("09:32", "09:58", "124.00", 100),
       ("09:59", "09:59", "125.00", 1), ("10:00", "10:28", "124.00", 100), ("10:29", "10:29", "125.50", 1),
       ("10:30", "15:59", "124.00", 100)]
W18 = [D[k] for k in range(17, 3, -1)]
E17 = {"10:00": dc("130.50", S64, "128.00", "128.00", upto(G17, "10:00")),
       "10:30": dc("127.50", S64, "128.00", "128.00", upto(G17, "10:30"))}
E18 = {"10:00": dc("125.00", F(57, 3584), "128.00", "128.00", upto(G18, "10:00"), W18),
       "10:30": dc("125.50", F(53, 3584), "128.00", "128.00", upto(G18, "10:30"), W18)}
f.case("B: band_vwap over two sessions, one without a return", "Session 17 opens a long at 130.50, above the band and below VWAP, "
       "and closes it at 10:30 (127.50, inside). Session 18 opens a short at 125.00, below the band and above VWAP, and closes "
       "it at 10:30 (125.50, still so). Minute 10:45 of session 18 is missing, G-data, so VWAP is unknown at 11:00.",
       {D[17]: day(*G17), D[18]: dict(day(*G18), omit=["10:45"])}, cal=18, closes=C128, gaps=[[D[18], "10:45", GD]])
sd18_ = b1.stdev((C128 + ["128.00"])[2:17], 13)
is_floor(1375, F("95763.328"), F(Decimal("0.02") / sd18_), "128.00")
W = ("Counts over the cell: above 1, below 2. The decisions of session 18 that were recorded with their figures count, "
     "although the session has no return. The 11:00 decision has no figures and does not. ")
UN18 = undecided(band_window_status="complete", window_dates=W18, passed_over=[])
for specs, run, tr, A18, lits, r_ in (
        (["B1-paper"], r_paper(D[17]),
         [bp((1, "09:59", "130.50", "10:29", "127.50", "signal"), 781, "130.501", "127.499", "-3.009", "-2350.029"),
          bp((-1, "09:59", "125.00", "10:29", "125.50", "signal"), 762, "124.999", "125.501", "-0.509", None, date=D[18])],
         "97649.971", ((-0.02350029, -0.9975032566652186, -0.02350029, -5.92207308, None, None, 0.02350029),
                       (-0.0464483163699159, -0.9975032566652186, -0.02350029, -5.92207308, None, None,
                        0.0464483163699159)), "-0.02350029"),
        (["B2-paper"], r_paper(D[17]),
         [bp((1, "09:59", "130.50", "10:29", "127.50", "signal"), 1408, "130.501", "127.499", "-3.009", "-4236.672"),
          bp((-1, "09:59", "125.00", "10:29", "125.50", "signal"), 1375, "124.999", "125.501", "-0.509", None, date=D[18])],
         "95763.328", ((-0.04236672, -0.9999817103218271, -0.04236672, -10.67641344, None, None, 0.04236672),
                       (-0.0829385010364416, -0.9999817103218271, -0.04236672, -10.67641344, None, None,
                        0.0829385010364416)), "-0.04236672"),
        ([EXEC[0], EXEC[2]], xrun(D[17]),
         [bx((1, "10:01", "131.00", "10:31", "127.00", "signal"), 781, "131.01", "126.99", "-4.027", "-3145.087"),
          bx((-1, "10:01", "124.00", "10:31", "124.00", "signal"), 756, "123.99", "124.01", "-0.027", None, date=D[18])],
         "96854.913", ((-0.03145087, -0.9996818315224814, -0.03145087, -7.92561924, None, None, 0.03145087),
                       (-0.0619125827762431, -0.9996818315224814, -0.03145087, -7.92561924, None, None,
                        0.0619125827762431)), "-0.03145087")):
    lo = cell7(lits[1], [F(r_)] * 2)
    f.run(specs, run, W + "One return is described, 1 of 2. The observed range is that one return, so both scenarios hold it "
          "twice: no deviation, no volatility and no Sharpe ratio.", tr,
          {D[17]: bsn(tr[:1]), D[18]: bsn(tr[1:], [DQ], A=F(A18), status="unpriced", ctx=["vwap_input"])},
          {D[17]: acted(E17, {"10:00": (0, "open_long"), "10:30": (1, "close")}),
           D[18]: dict(acted(E18, {"10:00": (0, "open_short"), "10:30": (-1, "close")}), **{"11:00": UN18})},
          cell=cel("incomplete", 2, 1, own=[D[18]], fl={DQ: 1}, bv=pair(1, 2), low=lo, high=lo,
                   desc=dict(cell7(lits[0], [F(r_)]), n=1, of=2)))

f.case("B: warm-up sessions are left out of flag_sessions", "The run starts at session 14. The last bars of sessions 13 and 16 are "
       "missing, G-notrade, so sessions 14 and 17 have a carried previous close. Every price stays inside its band.",
       {D[13]: {"use": "up", "bars": {"15:58": bar("130.60", 1000)}, "omit": ["15:59"]},
        D[16]: {"use": "down", "bars": {"15:58": bar("132.00", 1000)}, "omit": ["15:59"]},
        T: day(("09:30", "15:59", "132.00", 1000))}, gaps=[[D[13], "15:59", GN], [D[16], "15:59", GN]])
ZERO7 = (0.0, 0.0, 0.0, 0.0, None, None, 0.0)
NPC, NVU = "no_trade_pc_undefined", "no_trade_vol_undefined"
for specs, go, bv, b2 in ((["B0-paper"], r_paper, None, False), (["B1-paper"], r_paper, pair(0, 0), False),
                          (["B2-paper"], r_paper, pair(0, 0), True), ([EXEC[0]], xrun, pair(0, 0), False),
                          ([EXEC[1]], xrun, None, False), ([EXEC[2]], xrun, pair(0, 0), True),
                          ([EXEC[3]], xrun, None, True)):
    warm, n = (2, 2) if b2 else (1, 3)
    ss = {D[14]: b1.WARM, D[15]: b1.WARM if b2 else bsn([]), D[16]: bsn([])}
    w = "Warm-up: session 14%s. " % (" and, without the 15 closes of the volatility window, 15" if b2 else "")
    f.run(specs, go(D[14]), w + "Its carried previous close raises no flag there (IC-51), so pc_carried counts one session, 17, "
          "and not two. All returns are zero: ann_return and mean_ret_252 are 0, volatility and Sharpe ratio null.", [],
          dict(ss, **{T: bsn([], ["pc_carried"], pc_status="carried", PC_raw=F(132))}), orders=[] if go is xrun else None,
          cell=cel("complete", n, warm=warm, fl={"pc_carried": 1}, bv=bv, head=cell7(ZERO7, [0] * n)))
    fl = [NPC, NVU] if b2 else [NPC]
    if b2:
        ss[D[16]] = bsn([], [NVU])
    f.run(specs, go(D[14], pc_rule="strict"), w + "pc_rule = strict: the closes of sessions 13 and 16 are undefined on verified "
          "evidence. Session 17 has no previous close." + (" Both closes lie in the volatility windows: sessions 16 and 17 have "
                                                          "no volatility, and session 17 carries both flags (IC-14)."
                                                          if b2 else " Session 14 would have none either, and carries no flag."),
          [], dict(ss, **{T: bsn([], fl, pc_status="undefined", PC_raw=None)}), orders=[] if go is xrun else None,
          cell=cel("complete", n, warm=warm, fl=dict({NPC: 1}, **({NVU: 2} if b2 else {})), bv=bv,
                   head=cell7(ZERO7, [0] * n)))

f.acase("A: flag_sessions counts sessions", "Six sessions under fre. 1: long, minutes 10:00 and 12:00 missing, G-notrade. 2: bar "
        "09:36 opens at 98.85, below the stop. 3: flat candle. 4: stop 99.80 close to the entry, so the cap sets the size; minute "
        "09:50 missing, G-notrade. 5: opening minute 09:32 missing, G-notrade. 6: bar 09:35 opens at the stop, 99.00, and bar "
        "09:36 is missing, G-notrade.",
        {A1: aday(AL, OUT3, omit=["10:00", "12:00"]),
         A2: aday(AL, [("09:35", "09:35", "100.50"), ("09:37", "09:37", "99.20"), ("09:38", "15:59", "100.90")],
                  {"09:36": ("98.85", "99.30", "98.60", "99.15")}),
         A4: aday(rng("99.90", "100.10", "99.80", "100.00"), [("09:35", "09:35", "100.00"), ("09:36", "15:58", "100.10"),
                                                               ("15:59", "15:59", "100.50")], omit=["09:50"]),
         A5: aday(AL, OUT3, omit=["09:32"]),
         A6: aday(AL, [("09:37", "15:59", "100.00")], {"09:35": ("99.00", "99.30", "99.00", "99.30")})}, cal=6,
        gaps=[[A1, "10:00", GN], [A1, "12:00", GN], [A4, "09:50", GN], [A5, "09:32", GN], [A6, "09:36", GN]])
FLATDAY = dict(ses([], A=25000), direction=0)
VDAY = dict(ses([], [VERIF], A=25000), **NOB)
W = ("A flag counts once for a session, whatever the number of minutes behind it. Sessions 1 and 4 carry "
     "carried_through_notrade. fre: ann_return is null, mean_ret_252 is stated. ")
tr = [ap((1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "100.50", "101.00", "0.499", "82.834", date=A1,
         flags=[CN]),
      ap((1, 166, "99.00", "100.50", "09:36", "98.85", "stop", "gap_open"), "100.50", "98.85", "-1.651", "-274.066"),
      ap((1, 1000, "99.80", "100.00", "15:59", "100.50", "scheduled", None), "100.00", "100.50", "0.499", "499", date=A4,
         flags=[CB, CN])]
f.run(A_PAPER, rp(A1, equity_rule="fre"), W + "Session 6: the entry price is the stop, no planned risk (IC-13).", tr,
      {A1: asn(tr[:1], 1, "99.00", "100.50", "risk"), A2: asn(tr[1:2], 1, "99.00", "100.50", "risk"), A3: FLATDAY,
       A4: asn(tr[2:], 1, "99.80", "100.00", "cap"), A5: VDAY, A6: asn([], 1, "99.00", "99.00", None, flags=[ZR])},
      cell=cel("complete", 6, fl={CN: 2, CB: 1, VERIF: 1, ZR: 1}, head=cell7(
          (0.01231072, None, 0.0020517866666666666, 0.51705024, 0.15942629375027545, 3.2431930005843634,
           0.010926436781425894), [F(x) / 25000 for x in ("82.834", "-274.066", 0, "499", 0, 0)], True)))
tr = [ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99", "0.373", "74.6", "s_out",
         date=A1, flags=[APX, CN]),
      ax((1, 200, "99.00", "98.85", "09:37", "99.20", "through_stop", "next_bar_open_scenario"), "98.86", "99.19", "0.323",
         "64.6", "s_stop", flags=THRU, xc=CBS, adv=("98.60", "98.59", "-55.4")),
      ax((1, 250, "99.80", "100.10", "15:59", "100.50", "scheduled", None), "100.11", "100.49", "0.373", "93.25", "s_out",
         date=A4, flags=[APX, CB, CN])]
f.run(A_EXEC, ra(first=A1, equity_rule="fre"), W + "Session 6: bar 09:35 is no input at E1; the order of bar 09:36 expires.", tr,
      {A1: asn(tr[:1], 1, "99.00", "100.25", "risk"), A2: asn(tr[1:2], 1, "99.00", "100.25", "risk"), A3: FLATDAY,
       A4: asn(tr[2:], 1, "99.80", "100.00", "cap"), A5: VDAY, A6: asn([], 1, "99.00", "100.25", "risk", flags=[EXP])},
      cell=cel("complete", 6, fl={CN: 2, APX: 2, THRU1: 1, CB: 1, VERIF: 1, EXP: 1}, head=cell7(
          (0.009298, None, 0.0015496666666666666, 0.390516, 0.027573623831480692, 14.16266510295065, 0.0),
          [F(x) / 25000 for x in ("74.6", "64.6", 0, "93.25", 0, 0)], True)))

G1 = aday(AL, [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60"), ("09:37", "10:59", "102.00"),
               ("11:00", "15:58", "106.00"), ("15:59", "15:59", "107.00")])
G5 = aday(AL, [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60"), ("09:37", "15:58", "102.00"),
               ("15:59", "15:59", "103.00")])


def gain_loss(k, ns, nets, A_2):
    """Sessions 1 and 2 of S-7, in a paper (0) or an -exec file (1)."""
    mk = (mkp, mkx)[k]
    tr = [mk(0, ns[0], nets[0], 25000, A1), mk(1, ns[1], nets[1], F(A_2), A2)]
    pref = ("100.50", "100.25")[k]
    return tr, {A1: asn(tr[:1], 1, "99.00", pref, "risk"), A2: asn(tr[1:], 1, "99.00", pref, "risk", A=F(A_2))}


W = "ann_return = (1 + total) to the power 252/3, less one, and mean_ret_252 = 252 x mean: two different figures. "
f.acase("A: a complete cell", "Sessions 1 and 2 of S-7, a gain and a stop, and a flat candle.",
        {A1: G1, A2: aday(AL, OUT3, STOPL)}, cal=3)
for k, specs, go, fre, ns, nets, A_2, lits in (
        (0, A_PAPER, rp, False, (166, 173), ("1078.834", "-259.673"), "26078.834",
         (0.03276644, 14.00299022954192, 0.011065376005464048, 2.7884747533769403, 0.44816062412309127, 6.222043176669311,
          0.009957231983607855)),
        (0, A_PAPER, rp, True, (166, 166), ("1078.834", "-249.166"), "25000",
         (0.03318672, None, 0.01106224, 2.78768448, 0.448216234948631, 6.219508046868248, 0.009554338203924302)),
        (1, A_EXEC, ra, False, (200, 210), ("1274.6", "-341.67"), "26274.6",
         (0.0373172, 20.705642407808945, 0.012660062143667269, 3.1903356602041515, 0.5368818527054919, 5.942342144975087,
          0.013003813568998195)),
        (1, A_EXEC, ra, True, (200, 200), ("1274.6", "-325.4"), "25000",
         (0.037968, None, 0.012656, 3.189312, 0.5369552583819251, 5.939623367523684, 0.012384584351426853))):
    tr, ss = gain_loss(k, ns, nets, A_2)
    f.run(specs, go(A1, **({"equity_rule": "fre"} if fre else {})),
          "fre: equity does not compound and ann_return is null. mean_ret_252 = 252 x mean." if fre else W, tr,
          dict(ss, **{A3: dict(FLATDAY, A=25000 if fre else F(A_2) + F(nets[1]))}),
          cell=cel("complete", 3, fl={APX: 1} if k else {},
                   head=cell7(lits, [F(nets[0]) / 25000, F(nets[1]) / F(A_2), 0], fre)))

f.acase("A: an incomplete cell", "Sessions 1 and 2 as before. Session 3: long, minute 10:15 missing, G-data. Session 4: a flat "
        "candle. Session 5: a gain.",
        {A1: G1, A2: aday(AL, OUT3, STOPL), A3: aday(AL, OUT3, omit=["10:15"]), A5: G5}, cal=5, gaps=[[A3, "10:15", GD]])
W = ("Session 3 has no return, session 4 is a certain zero with unknown equity, session 5 has no return for want of equity. "
     "Described: sessions 1 and 2, so the powers are 252/2 there and 252/5 in the scenarios (r1, r2, x, 0, x), x the lower and "
     "then the higher of r1 and r2. ")
WF5 = ("fre: only session 3 has no return. Described: the other four. Scenarios (r1, r2, x, 0, r5). ann_return is null in every "
       "block, mean_ret_252 in none. ")
for k, specs, go, fre, ns, nets, A_2, n3, last, blocks in (
        (0, A_PAPER, rp, False, (166, 173), ("1078.834", "-259.673"), "26078.834", 172, None,
         ((0.03276644, 57.11212272266266, 0.01659806400819607, 4.18271213006541, 0.5961649164342097, 7.016031998466313,
           0.009957231983607855),
          (0.012301845089666075, 0.8519336908435268, 0.0026563328098352865, 0.6693958680784922, 0.3658352033837926,
           1.8297743407056382, 0.02957524376888737),
          (0.1238243545152363, 358.0883793369923, 0.023900569603278427, 6.022943540026164, 0.4222139972807855,
           14.265144165793059, 0.009957231983607855))),
        (1, A_EXEC, ra, False, (200, 210), ("1274.6", "-341.67"), "26274.6", 207, None,
         ((0.0373172, 100.12510041029654, 0.0189900932155009, 4.785503490306227, 0.7182614259118678, 6.662620764063444,
           0.013003813568998195),
          (0.010514450513354189, 0.6941171152843019, 0.0023945118586010824, 0.6034169883674728, 0.44035648211061157,
           1.3702920540088759, 0.03850634213902953),
          (0.14578672965068282, 951.4252822634405, 0.02798963728620036, 7.053388596122491, 0.5051302924703035,
           13.96350347873298, 0.013003813568998195))),
        (0, A_PAPER, rp, True, (166, 166), ("1078.834", "-249.166"), "25000", 166, (166, "414.834"),
         ((0.04978008, None, 0.01244502, 3.13614504, 0.3685908834380536, 8.508471535561105, 0.009554338203924302),
          (0.03981344, None, 0.007962688, 2.006597376, 0.3566643628323355, 5.626010291763527, 0.019108676407848604),
          (0.09293344, None, 0.018586688, 4.683845376, 0.3865510802613748, 12.117015357538044, 0.009554338203924302))),
        (1, A_EXEC, ra, True, (200, 200), ("1274.6", "-325.4"), "25000", 200, (200, "474.6"),
         ((0.056952, None, 0.014238, 3.587976, 0.44128982780934345, 8.130656484450311, 0.012384584351426853),
          (0.043936, None, 0.0087872, 2.2143744, 0.4283557774822233, 5.169474806702931, 0.024769168702853707),
          (0.107936, None, 0.0215872, 5.4399744, 0.4627159682811908, 11.756616959227452, 0.012384584351426853)))):
    tr, ss = gain_loss(k, ns, nets, A_2)
    pref, e3 = (("100.50", "100.50"), ("100.25", "100.60"))[k]
    A_3 = 25000 if fre else F(A_2) + F(nets[1])
    is_floor(n3, F(A_3) / 100, 1, F(pref) - 99)
    t3_ = a_open((1, n3, "99.00", e3), date=A3, eb=("09:35", "09:36")[k], lvl=("paper", "E1")[k])
    t5_ = (mkp, mkx)[k](4, *(last or (None, None)), 25000, A5)
    a, b_ = F(nets[0]) / 25000, F(nets[1]) / F(A_2)
    r5 = [0, F(last[1]) / 25000] if fre else None
    ss[A3] = asn([t3_], 1, "99.00", pref, "risk", A=A_3, flags=[DQ], status="unpriced", ctx=["open_position"])
    if fre:
        ss[A4], ss[A5] = FLATDAY, asn([t5_], 1, "99.00", pref, "risk")
    else:
        ss[A4] = dict(ses([], A=None, eq="unknown"), direction=0)
        ss[A5] = asn([t5_], 1, "99.00", pref, "risk", A=None, eq="unknown", flags=["equity_unknown"], status="unpriced")
    fl = dict({DQ: 1}, **({} if fre else {"equity_unknown": 1}))
    if k:
        fl[APX] = 2
    f.run(specs, go(A1, **({"equity_rule": "fre"} if fre else {})), WF5 if fre else W, tr + [t3_, t5_], ss,
          cell=cel("incomplete", 5, 1 if fre else 2, own=[A3], eqo=[] if fre else [A5], since=None if fre else A4, fl=fl,
                   desc=dict(cell7(blocks[0], [a, b_] + (r5 or []), fre), n=4 if fre else 2, of=5),
                   low=cell7(blocks[1], [a, b_, b_] + (r5 or [0, b_]), fre),
                   high=cell7(blocks[2], [a, b_, a] + (r5 or [0, a]), fre)))

f.acase("A: growth of zero or less", "Session 1: long at 100.00 (paper) or 99.90 (E1) with the stop at 99.75: 1,000 shares. Bar "
        "11:00 opens at 74.90, far beyond the stop. Session 2: an ordinary long day.",
        {A1: aday(rng("99.80", "100.10", "99.75", "100.00"),
                  [("09:35", "09:35", "100.00"), ("09:36", "09:36", "99.90"), ("09:37", "10:59", "100.10"),
                   ("11:01", "15:59", "74.80")], {"11:00": ("74.90", "75.00", "74.50", "74.80")}),
         A2: aday(AL, OUT3)})
W = ("The risk term 250/0.25 and the cap term 4 x 25000/100 are both 1000: a tie, no cap_bound. Session 2 has %s left: the share "
     "count is not above zero, no order, zero return. 1 + total return = %s, so ann_return is null; the other figures stand. ")
t = ap((1, 1000, "99.75", "100.00", "11:00", "74.90", "stop", "gap_open"), "100.00", "74.90", "-25.101", "-25101", date=A1)
f.run(A_PAPER, rp(A1), W % ("-101 dollars", "-0.00404, below zero"), [t],
      {A1: asn([t], 1, "99.75", "100.00", "risk"), A2: no_size(1, "99.00", "100.50", -101)},
      cell=cel("complete", 2, fl={NZ: 1}, head=cell7(
          (-1.00404, None, -0.50202, -126.50904, 11.270321047849524, -11.224972160321824, 1.00404), [F("-1.00404"), 0])))
t = ax((1, 1000, "99.75", "99.90", "11:00", "74.90", "stop", "gap_open"), "99.90", "74.90", "-25", "-25000", "s_stop",
       cost=("0", "0", "0", "0"), date=A1)
f.run(A_EXEC, ra(first=A1, cost="Gross", margin=None, test={"cap": {"long": "4.00", "short": "4.00"}}),
      "E1, Gross, a cap of 4 as a test input. " + W % ("nothing", "0"), [t],
      {A1: asn([t], 1, "99.75", "100.00", "risk"), A2: no_size(1, "99.00", "100.25", 0)},
      cell=cel("complete", 2, fl={NZ: 1}, head=cell7(
          (-1.0, None, -0.5, -126.0, 11.224972160321824, -11.224972160321824, 1.0), [-1, 0])))
W = ("One session, so the power is 252. The largest double is about 1.7977E+308, and its 252nd root is about 16.72: ann_return is "
     "null when the session returns more than about 15.72 times its equity. ")
f.acase("A: an annualised figure too large for a double", "Hand-made prices, for the arithmetic only. Long: bar 09:34 closes at "
        "100.00 and the stop is 99.75. Bar 09:36 opens at 500.00, far above the price that set the size, and the last close is "
        "1000.00, short of the target 500 + 10 x 400.25 = 4502.50. A paper file of Strategy A cannot come near the limit: its "
        "target pays at most ten times a planned risk of 1% of equity.",
        {A2: aday(rng("99.80", "100.10", "99.75", "100.00"),
                  [("09:35", "09:35", "100.00"), ("09:36", "15:58", "500.00"), ("15:59", "15:59", "1000.00")])})
for cap, n, net, r_, lits, w in (
        ("3.00", 750, "375000", 15, (15.0, 2.0 ** 1008, 15.0, 3780.0, None, None, 0.0),
         "1 + total = 16, and 16 to the power 252 = 2 to the power 1008, about 2.7431E+303: a double holds it."),
        ("3.20", 800, "400000", 16, (16.0, None, 16.0, 4032.0, None, None, 0.0),
         "1 + total = 17, and 17 to the power 252 is about 1.1834E+310: no double holds it. The other figures stand.")):
    t = ax((1, n, "99.75", "500.00", "15:59", "1000.00", "scheduled", None), "500", "1000", "500", net, "s_out",
           cost=("0", "0", "0", "0"), flags=[APX, CB])
    f.run(A_EXEC, ra(cost="Gross", margin=None, test={"cap": {"long": cap, "short": "1.00"}}),
          W + "E1, Gross, a long cap of %s as a test input: %d = %s x 25000/100, below the risk term 1000. " % (cap, n, cap) + w,
          [t], {A2: asn([t], 1, "99.75", "100.00", "cap")},
          cell=cel("complete", 1, fl={APX: 1, CB: 1}, head=cell7(lits, [r_])))
EVEN = ["131.50", "132.00"] * 8
SDE = b1.stdev(b1.pick(EVEN, b1.VOL_PAPER), 13)
assert Decimal("0.02") / SDE > 4
is_floor(3030, 100000, 4, "132.00")
G = [QUIET10, ("10:29", "10:29", "135.00", 1), ("10:30", "10:30", "135.10", 1), ("10:31", "15:58", "135.20", 1),
     ("15:59", "15:59", ("135.20", "700.00", "135.20", "700.00"), 1)]
f.case("B: an annualised figure too large for a double", "Hand-made prices, for the arithmetic only. Long at 10:30, held to the last "
       "close, 700.00: the last bar runs from 135.20 to 700.00. The closes of the history move between 131.50 and 132.00, sd = "
       "%.8f, 0.02/sd = %.5f, so a leverage cap of 4 binds." % (SDE, Decimal("0.02") / SDE), {T: bday(G)}, closes=EVEN)
PE, XE = (1, "10:29", "135.00", "15:59", "700.00", "scheduled"), (1, "10:31", "135.20", "15:59", "700.00", "scheduled")
SE = dict(vol_window_status="complete", sigma_d=SDE)
ANN = {"4.27698187": (1.0994404856035332e+182, 1077.79943124), "4.27533161": (1.0161100081885142e+182, 1077.38356572),
       "17.1192273": (None, 4314.0452796), "17.1126219": (None, 4312.3807188)}
for specs, run, t, tot, bv, w in (
        (["B0-paper"], r_paper(), bp(PE, 757, "135.001", "699.999", "564.991", "427698.187"), "4.27698187", None, ""),
        (["B1-paper"], r_paper(), bp(PE, 757, "135.001", "699.999", "564.991", "427698.187"), "4.27698187", pair(0, 0), ""),
        (["B2-paper"], r_paper(), bp(PE, 3030, "135.001", "699.999", "564.991", "1711922.73"), "17.1192273", pair(0, 0),
         "The cap of 4 of the paper file."),
        ([X1[0]], xrun(T), bx(XE, 757, "135.21", "699.99", "564.773", "427533.161"), "4.27533161", pair(0, 0), ""),
        ([X1[1]], xrun(T), bx(XE, 757, "135.21", "699.99", "564.773", "427533.161"), "4.27533161", None, ""),
        ([X2[0]], xrun(T), bx(XE, 757, "135.21", "699.99", "564.773", "427533.161"), "4.27533161", pair(0, 0), ""),
        ([X2[1]], xrun(T), bx(XE, 757, "135.21", "699.99", "564.773", "427533.161"), "4.27533161", None, ""),
        ([X2[0]], xrun(T, margin="M-maint-ref"), bx(XE, 3030, "135.21", "699.99", "564.773", "1711262.19"), "17.1126219",
         pair(0, 0), "M-maint-ref: the long cap of 4.00."),
        ([X2[1]], xrun(T, margin="M-maint-ref"), bx(XE, 3030, "135.21", "699.99", "564.773", "1711262.19"), "17.1126219",
         None, "M-maint-ref: the long cap of 4.00.")):
    v, paper, (big, m252) = float(tot), specs[0] in PAPER, ANN[tot]
    q = "1 + total = %s, %s. " % (Decimal(tot) + 1, "and the figure is about %.4E: a double holds it" % big if big else
                                  "above 16.72: null. The other figures stand")
    f.run(specs, run, ("" if paper else "E1, S1. ") + W + "%d = floor(100000%s/132). " % (
        t["shares"], "" if big else " x 4") + q + w, [t], {T: bsn([t], **(SE if "B2" in specs[0] else {}))},
          cell=cel("complete", 1, fl={} if paper else {APX: 1}, bv=bv,
                   head=cell7((v, big, v, m252, None, None, 0.0), [F(tot)])))
f.na(NB, "A notebook file has no cell: the field is null (INTERFACE 3.5).")
f.na(CODE, "The cell of a code file holds only withheld and class (INTERFACE 3.5; F-B12). None of the figures of this row exists "
     "there.")

# ================================================================ S-18

f = fixture("S-18", "A bar of the second source that is itself invalid")
RS = "recovered_second_source"
BADW = {"close": "Its close lies outside its own low-high range. ", "open": "Its open lies outside its own low-high range. ",
        "nan": "One price, the high, is not a number. ", "zero": "One price, the low, is zero. ",
        "sound": "All four prices are finite and above zero, and the open and the close lie inside the range. "}
BADN = {"close": "the close outside its range", "open": "the open outside its range", "nan": "a price that is not a number",
        "zero": "a price of zero", "sound": "a sound bar"}
USED = "The second source's bar passes IC-92, so the minute is recovered before the run, for every file (IC-08, IC-09). "
NOUSE = "The second source's bar fails IC-92: it recovers nothing, and the minute stays as if the source did not have it. "


def spoil(o, h, l, c, bad_o, bad_c):
    """The sound bar and four that each fail one test of IC-92 only. bad_o, bad_c: an open and a close
    outside the range l to h."""
    assert F(l) <= F(o) <= F(h) and F(l) <= F(c) <= F(h)
    assert not F(l) <= F(bad_o) <= F(h) and not F(l) <= F(bad_c) <= F(h)
    return (("close", (o, h, l, bad_c)), ("open", (bad_o, h, l, c)), ("nan", (o, "NaN", l, c)), ("zero", (o, h, "0.00", c)),
            ("sound", (o, h, l, c)))


def from_second(d, t_, row, v_):
    return {"adjusted": False, "convention_proof": True, "days": {d: {"bars": {t_: [*row, v_]}}}}


def as_recovered(d, t_, row, v_):
    """The typing check reads the case's bars. Here the day holds the second source's bar, so the check
    gets the day with it. The fixture file is not touched."""
    name, inp, runs = f.raw[-1]
    inp = json.loads(json.dumps({k: v for k, v in inp.items() if k != "second"}))
    inp["days"][d].setdefault("bars", {})[t_] = [*row, v_]
    if t_ in inp["days"][d].get("omit", ()):
        inp["days"][d]["omit"].remove(t_)
    inp["gaps"] = [g for g in inp.get("gaps", ()) if g[:2] != [d, t_]]
    f.raw[-1] = (name, inp, runs)


def got(kind, row):
    return ("The second source, unadjusted and with a convention proof, has the bar: open %s, high %s, low %s, close %s. "
            % row) + BADW[kind]


GONE = {"class": "incomplete", "recovered": []}
CRT = {"class": "complete_recovered", "recovered": [T], "n_unpriced": 0}


def stopped_at_10(w):
    """Strategy A with the sound bar 10:00 in the table: its low reaches the stop."""
    w += "Its low, 98.80, reaches the stop: out at 99.00. "
    cl, sz = dict(CRT, recovered=[A2]), "166 = floor(250/1.50)."
    r = (1, 166, "99.00", "100.50", "10:00", "99.00", "stop", LVL)
    t = ap(r, "100.50", "99.00", "-1.501", "-249.166")
    f.run(A_PAPER, rp(), w + sz, [t], {A2: asn([t], 1, "99.00", "100.50", "risk", flags=[RS])}, cell=cl)
    t = ax((1, 200, "99.00", "100.60", "10:00", "99.00", "stop", LVL), "100.61", "98.99", "-1.627", "-325.4", "s_stop")
    f.run(A_EXEC, ra(), "E1, S1. " + w + "200 = 250/1.25.", [t], {A2: asn([t], 1, "99.00", "100.25", "risk", flags=[RS])},
          orders=[oa(1, EB, "100.60")], cell=cl)
    for n in NB:
        t = an(n, r, "99.0", S10R, -1.5, -249.166)
        f.run([n], {}, w + "The notebook sees the bar as a row. " + sz, [t], {A1: NB1, A2: dict(nsn([t], 1), flags=[RS])})


def unseen_at_10(w):
    """The notebooks without a row 10:00."""
    for n in NB:
        t = an(n, (1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "99.0", S10R, 0.5, 82.834)
        f.run([n], {}, w + "The day has no row 10:00, so its low is not seen: held to the last close. 166 = floor(250/1.50).", [t],
              {A1: NB1, A2: nsn([t], 1)})


# a missing minute in an open position, Strategy A
for kind, row in spoil("100.70", "100.70", "98.80", "99.40", "100.80", "98.60"):
    f.acase("A: minute 10:00 missing, " + BADN[kind], "Long, stop 99.00. Bar 10:00 is missing, G-data. " + got(kind, row),
            {A2: aday(AL, OUT3, omit=["10:00"])}, gaps=[[A2, "10:00", GD]], second=from_second(A2, "10:00", row, 1000))
    if kind == "sound":
        as_recovered(A2, "10:00", row, 1000)
        stopped_at_10(USED)
        continue
    w = NOUSE + "It is a data gap in an open position: its state is unknown from 10:00, and no return is recorded. "
    s_ = dict(flags=[DQ], status="unpriced", ctx=["open_position"])
    f.run(A_PAPER, rp(), w, [a_open((1, 166, "99.00", "100.50"), eb="09:35", lvl="paper")],
          {A2: asn([], 1, "99.00", "100.50", "risk", **s_)}, cell=dict(GONE, unpriced_own=[A2]))
    f.run(A_EXEC, ra(), "E1. " + w + ("In Strategy A a delivered bar with such an open or close would be used as it stands "
                                      "(IC-07); a bar of the second source is not. " if kind in ("open", "close") else ""),
          [a_open((1, 200, "99.00", "100.60"))], {A2: asn([], 1, "99.00", "100.25", "risk", **s_)},
          orders=[oa(1, EB, "100.60")], cell=dict(GONE, unpriced_own=[A2]))
    unseen_at_10(NOUSE)

# a missing decision bar, Strategy B
HB = [("09:30", "10:28", "132.00", 1000), ("10:30", "10:30", "135.10", 1), ("10:31", "15:58", "135.20", 1),
      ("15:59", "15:59", "136.00", 1)]
LXR = (1, "10:31", "135.20", "15:59", "136.00", "scheduled")
CODE3 = ((CODE[:2], "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm"))


def long_day(why, dec, flags, cl, only=None):
    """The long at 10:30 in the paper and -exec files: 135.00 or E1 135.20, held to 136.00."""
    for sid, n, net, v_ in (("B0-paper", 757, "750.187", False), ("B1-paper", 757, "750.187", True),
                            ("B2-paper", 1462, "1448.842", True)):
        if only and sid not in only:
            continue
        t = bp(LP, n, "135.001", "135.999", "0.991", net)
        f.run([sid], r_paper(), why + N_STD["tP2" if n == 1462 else "tP"] + ".", [t],
              {T: bsn([t], flags, **base("132.00", "132.00"))},
              {T: acted(dec, {"10:00": (0, "none"), "10:30": (0, "open_long")}, v_)}, cell=cl)
    if only:
        return
    t = bx(LXR, 757, "135.21", "135.99", "0.773", "585.161")
    f.run(EXEC, xrun(T), "E1, S1. " + why + N_STD["tP"] + "; in B2-exec cap_d = 1.00 binds.", [t],
          {T: bsn([t], flags, **base("132.00", "132.00"))},
          {T: acted(dec, {"10:00": (0, "none"), "10:30": (0, "open_long")})},
          orders=[od("open", 1, 757, "10:30", ("10:31", "135.20"))], cell=cl)


def long_code(why, dec, sig, row, shares, nets, oday="132.00", pc="132.00", status="resolved", N=N_STD):
    """The four code files: one long, with the stated share counts and net results."""
    bad = status == "unresolved"
    for (specs, k_, dv), n, nt in zip(CODE3, shares, nets):
        t = bc(row, b1.is_round(n, 100000, F(Decimal("0.02") / N[dv]) if dv else 1, oday), nt)
        f.run(specs, {}, why + "%d = round(100000 x %.5f/%s)." % (n, Decimal("0.02") / N[dv] if dv else 1, oday), [t],
              {T: cses([t], n, oday, pc, dvol=N[dv] if dv else None, b2=bool(dv), status=status, labels=[LAB_IN] if bad else [])},
              {T: signals(dec, sig)}, cell=WI if bad else WH)


STDN, STDW = (758, 1292, 1307), ("752.694", "1282.956", "1297.851")
D11 = {"10:00": QUIET["10:00"], "11:00": dc("135.20", S64, "132.00", "132.00", vw(
    ("132.00", 1000, 59), ("135.10", 1, 1), ("135.20", 1, 29)))}


def long_at_1030(w):
    """Strategy B with the sound bar 10:29 in the table."""
    dz = {"10:00": QUIET["10:00"], "10:30": dc("135.00", S64, "132.00", "132.00", vw(
        ("132.00", 1000, 59), (tp3("135.20", "134.60", "135.00"), 1, 1)))}
    w += "Its close, 135.00, is above UB = 134.0625: long. "
    long_day(w, dz, [RS], CRT)
    long_code(w, dz, {"10:00": 0, "10:30": 1}, LP, STDN, STDW)


def code_at_11(w, status="unresolved"):
    """The code files without a row 10:29. The missing minute is a data gap unless the status says otherwise."""
    long_code(w, D11, {"10:00": 0, "11:00": 1},
              (1, "10:59", "135.20", "15:59", "136.00", "scheduled"), STDN, ("601.094", "1024.556", "1036.451"),
              status=status)


def lost_at_10(use):
    """Strategy A: minute 10:00 is a data gap that nothing recovers."""
    w = use + "A data gap in an open position: its state is unknown from 10:00, and no return is recorded (SPEC 2.6). "
    s_ = dict(flags=[DQ], status="unpriced", ctx=["open_position"])
    f.run(A_PAPER, rp(), w, [a_open((1, 166, "99.00", "100.50"), eb="09:35", lvl="paper")],
          {A2: asn([], 1, "99.00", "100.50", "risk", **s_)}, cell=dict(GONE, unpriced_own=[A2]))
    f.run(A_EXEC, ra(), "E1. " + w, [a_open((1, 200, "99.00", "100.60"))], {A2: asn([], 1, "99.00", "100.25", "risk", **s_)},
          orders=[oa(1, EB, "100.60")], cell=dict(GONE, unpriced_own=[A2]))
    unseen_at_10(use)


def lost_at_1030(use):
    """Strategy B: the decision bar 10:29 is a data gap that nothing recovers."""
    w = use + ("The 10:30 decision has no price: 132.00 of bar 10:28 is not carried, and no return is recorded. The bar stands as "
               "decision_bar alone (IC-57). ")
    for specs, v_ in ((["B0-paper"], False), (PAPER[1:], True), (EXEC, True)):
        f.run(specs, xrun(T) if specs == EXEC else r_paper(), w, [],
              {T: bsn([], [DQ], status="unpriced", ctx=["decision_bar"])},
              {T: dict(acted(QUIET, {"10:00": (0, "none")}, v_), **{"10:30": undecided(**COMPLETE)})},
              orders=[] if specs == EXEC else None, cell=dict(GONE, unpriced_own=[T]))
    code_at_11(use + "No row 10:29, so the listing decides next at row 10:59: 135.20 is above UB, long, and out at 136.00. The "
               "missing minute is a data gap: unresolved. ")


for kind, row in spoil("134.80", "135.20", "134.60", "135.00", "135.40", "135.30"):
    f.case("B: decision bar 10:29 missing, " + BADN[kind], "Bar 10:29 is missing, G-data. " + got(kind, row),
           {T: day(*HB)}, gaps=[[T, "10:29", GD]], second=from_second(T, "10:29", row, 1))
    if kind == "sound":
        as_recovered(T, "10:29", row, 1)
        long_at_1030(USED)
        continue
    w = NOUSE + "The 10:30 decision has no price and cannot be evaluated; no return is recorded. The bar stands as decision_bar " \
                "alone (IC-57). "
    for specs, v_ in ((["B0-paper"], False), (PAPER[1:], True), (EXEC, True)):
        f.run(specs, xrun(T) if specs == EXEC else r_paper(), w, [],
              {T: bsn([], [DQ], status="unpriced", ctx=["decision_bar"])},
              {T: dict(acted(QUIET, {"10:00": (0, "none")}, v_), **{"10:30": undecided(**COMPLETE)})},
              orders=[] if specs == EXEC else None, cell=dict(GONE, unpriced_own=[T]))
    code_at_11(NOUSE + "No row 10:29, so the listing decides next at row 10:59: 135.20 is above UB, long, and out at 136.00. The "
               "missing minute is a data gap: unresolved. ")

# a delivered bar 09:30 that is itself invalid, Strategy B
HO = [("09:31", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1), ("10:30", "10:30", "135.10", 1),
      ("10:31", "15:58", "135.20", 1), ("15:59", "15:59", "136.00", 1)]
DSTD = {"10:00": QUIET["10:00"], "10:30": O1030["10:30"]}
OPENQ = spoil("132.00", "132.50", "131.50", "132.00", "132.70", "132.80")
BADOPEN = ["131.00", "132.50", "131.50", "132.00", 1000]


def opened_right(use):
    """Strategy B: the sound second bar takes the place of a delivered bar 09:30 with an invalid open."""
    w = "A delivered bar 09:30 with an invalid open counts as missing, G-data (IC-07). " + use + "Oday = 132.00. "
    long_day(w, DSTD, [RS], CRT)
    long_code(use + "The listing reads the recovered row: Oday = 132.00, and no price of the day is invalid. ", DSTD,
              {"10:00": 0, "10:30": 1}, LP, STDN, STDW)


def not_opened(use):
    """Strategy B: nothing takes the place of that bar."""
    w = "The delivered bar counts as missing, G-data, as the opening input (IC-07). " + use + "No day open: nothing is modelled. "
    s_ = dict(bsn([], [DQ], status="unpriced", ctx=["opening_input"]), Oday=None)
    f.run(PAPER, r_paper(), w, [], {T: s_}, cell=dict(GONE, unpriced_own=[T]))
    f.run(EXEC, xrun(T), w, [], {T: s_}, orders=[], cell=dict(GONE, unpriced_own=[T]))
    dz = {"10:00": dc("132.00", S64, "132.00", "131.00", F(132)),
          "10:30": dc("135.00", S64, "132.00", "131.00", O1030["10:30"]["vwap"])}
    long_code(use + "The listing reads the delivered row as it stands: Oday = 131.00, UB = 132 x 65/64 = 134.0625, long. An "
              "invalid price stands in the day: unresolved (IC-41). ", dz, {"10:00": 0, "10:30": 1}, LP, (763, 1302, 1317),
              ("757.659", "1292.886", "1307.781"), oday="131.00", status="unresolved")


for kind, row in OPENQ:
    f.case("B: bar 09:30 delivered with an invalid open, " + BADN[kind], "The delivered bar 09:30 opens at 131.00, below its own "
           "low: high 132.50, low 131.50, close 132.00. " + got(kind, row), {T: day(*HO, bars={"09:30": BADOPEN})},
           second=from_second(T, "09:30", row, 1000))
    if kind == "sound":
        as_recovered(T, "09:30", row, 1000)
        opened_right(USED)
    else:
        not_opened(NOUSE)
for kind, row in OPENQ:
    f.case("B: bar 09:30 delivered with an invalid close, " + BADN[kind], "The delivered bar 09:30 closes at 131.00, below its own "
           "low: open 132.00, high 132.50, low 131.50. " + got(kind, row),
           {T: day(*HO, bars={"09:30": ["132.00", "132.50", "131.50", "131.00", 1000]})},
           second=from_second(T, "09:30", row, 1000))
    if kind == "sound":
        as_recovered(T, "09:30", row, 1000)
        w = "A delivered bar with an invalid close counts as missing, G-data (IC-07). " + USED + "Oday = 132.00. "
        long_day(w, DSTD, [RS], CRT)
        long_code(USED + "The listing reads the recovered row, and no price of the day is invalid. ", DSTD,
                  {"10:00": 0, "10:30": 1}, LP, STDN, STDW)
        continue
    w = ("IC-07: an invalid close makes the bar missing, G-data, for the decision price, VWAP, a fill reference and the scheduled "
         "exit. The opening input reads the open, which is valid: Oday = 132.00. ")
    long_day(w + NOUSE + "B0-paper reads no VWAP, so nothing it reads is missing. ", DSTD, [], {"class": "complete", "recovered": []},
             only=["B0-paper"])
    w += NOUSE + "VWAP is unknown at the first decision, 10:00: no return is recorded. "
    s_ = bsn([], [DQ], status="unpriced", ctx=["vwap_input"], **base("132.00", "132.00"))
    dz = {T: {"10:00": undecided(**COMPLETE)}}
    f.run(PAPER[1:], r_paper(), w, [], {T: s_}, dz, cell=dict(GONE, unpriced_own=[T]))
    f.run(EXEC, xrun(T), w, [], {T: s_}, dz, orders=[], cell=dict(GONE, unpriced_own=[T]))
    tp_ = (tp3("132.50", "131.50", "131.00"), 1000, 1)
    dz = {"10:00": dc("132.00", S64, "132.00", "132.00", vw(tp_, ("132.00", 1000, 29))),
          "10:30": dc("135.00", S64, "132.00", "132.00", vw(tp_, ("132.00", 1000, 58), ("135.00", 1, 1)))}
    long_code(NOUSE + "The listing reads the delivered row as it stands, its close in VWAP included, and opens a long. An invalid "
              "price stands in the day: unresolved (IC-41). ", dz, {"10:00": 0, "10:30": 1}, LP, STDN, STDW, status="unresolved")

# the last bar of the previous session
C133 = with_close(STD, d16="133.50")
N133 = counts("132.00", C133, P=757, P2=1299, X2=757, C=758, CP2=1292, CM2=1203)
D133 = {"10:00": dc("135.00", S64, "133.50", "132.00", V26["10:00"]),
        "10:30": dc("136.00", S64, "133.50", "132.00", V26["10:30"])}


def late_at_1030(use):
    """The previous close is the sound second bar's, 133.50."""
    w = use + "PC = 133.50, UB = 133.50 x 65/64 = 135.5859375: 135.00 at 10:00 is inside, 136.00 at 10:30 is above. "
    pc, ac = base("132.00", "133.50", "recovered"), {"10:00": (0, "none"), "10:30": (0, "open_long")}
    r, rx = (1, "10:29", "136.00", "15:59", "137.00", "scheduled"), (1, "10:31", "136.20", "15:59", "137.00", "scheduled")
    for sid, n, net, v_ in (("B0-paper", 757, "750.187", False), ("B1-paper", 757, "750.187", True),
                            ("B2-paper", 1299, "1287.309", True)):
        t = bp(r, n, "136.001", "136.999", "0.991", net)
        f.run([sid], r_paper(), w + N133["tP2" if n == 1299 else "tP"] + ".", [t],
              {T: bsn([t], [RS], **dict(pc, **(vol(N133) if n == 1299 else {})))}, {T: acted(D133, ac, v_)}, cell=CRT)
    t = bx(rx, 757, "136.21", "136.99", "0.773", "585.161")
    for specs, more in ((X1, {}), (X2, vol(N133))):
        f.run(specs, xrun(T), "E1, S1. " + w + N133["tP"] + ("; cap_d = 1.00 binds." if more else "."), [t],
              {T: bsn([t], [RS], **dict(pc, **more))}, {T: acted(D133, ac)},
              orders=[od("open", 1, 757, "10:30", ("10:31", "136.20"))], cell=CRT)
    long_code(use + "The listing sees the row: the previous close is 133.50, and nothing is missing. ", D133,
              {"10:00": 0, "10:30": 1}, r, (758, 1292, 1203), ("752.694", "1282.956", "1194.579"), pc="133.50", N=N133)


for kind, row in spoil("133.20", "133.80", "133.00", "133.50", "133.90", "133.90"):
    f.case("B: last bar of the previous session missing, " + BADN[kind], "Bar 15:59 of session 16 is missing, G-data. Bar 15:58 "
           "closes at 131.00. " + got(kind, row), {D[16]: D16S, T: T26}, gaps=[[D[16], "15:59", GD]],
           second=from_second(D[16], "15:59", row, 1000))
    if kind != "sound":
        lost_pc(NOUSE + "PC is unknown and the session has no recorded return. Neither the second source's close nor 131.00 is used.")
        code131(NOUSE + "The listing takes the last bar present, 15:58: 131.00. The minute is a data gap: unresolved on both days.",
                "unresolved")
        continue
    as_recovered(D[16], "15:59", row, 1000)
    late_at_1030(USED)

# the same for a minute of class G-notrade: a bar of either kind contradicts the class (IC-92)
AGAINST = ("The second source's bar passes IC-92, so it contradicts the class: the minute is G-data, and it is recovered before the "
           "run, for every file (SPEC 4.8, IC-08, IC-09). ")
LOSES = ("The second source's bar fails IC-92, so it recovers nothing. It is still a bar of that source for the minute, and it "
         "contradicts the class: the minute is G-data and stays so, with nothing to recover it (SPEC 4.8, IC-92). ")
for kind, row in spoil("100.70", "100.70", "98.80", "99.40", "100.80", "98.60")[1::3]:
    f.acase("A: minute 10:00 G-notrade, " + BADN[kind], "Long, stop 99.00. Bar 10:00 is missing, G-notrade, and no halt record covers "
            "it. " + got(kind, row), {A2: aday(AL, OUT3, omit=["10:00"])}, gaps=[[A2, "10:00", GN]],
            second=from_second(A2, "10:00", row, 1000))
    if kind == "sound":
        as_recovered(A2, "10:00", row, 1000)
        stopped_at_10(AGAINST)
    else:
        lost_at_10(LOSES)
for kind, row in spoil("134.80", "135.20", "134.60", "135.00", "135.40", "135.30")[::4]:
    f.case("B: decision bar 10:29 G-notrade, " + BADN[kind], "Bar 10:29 is missing, G-notrade, and no halt record covers it. Bar 10:28 "
           "closes at 132.00. " + got(kind, row), {T: day(*HB)}, gaps=[[T, "10:29", GN]], second=from_second(T, "10:29", row, 1))
    if kind == "sound":
        as_recovered(T, "10:29", row, 1)
        long_at_1030(AGAINST)
    else:
        lost_at_1030(LOSES)
for kind, row in spoil("133.20", "133.80", "133.00", "133.50", "133.90", "133.90"):
    f.case("B: last bar of the previous session G-notrade, " + BADN[kind], "Bar 15:59 of session 16 is missing, G-notrade, and no halt "
           "record covers it. Bar 15:58 closes at 131.00. " + got(kind, row), {D[16]: D16S, T: T26}, gaps=[[D[16], "15:59", GN]],
           second=from_second(D[16], "15:59", row, 1000))
    if kind == "sound":
        as_recovered(D[16], "15:59", row, 1000)
        late_at_1030(AGAINST)
        continue
    lost_pc(LOSES + "PC is unknown and the session has no recorded return. Neither the second source's close nor 131.00 is used.")
    code131(LOSES + "The listing takes the last bar present, 15:58: 131.00. The minute is a data gap: unresolved on both days.",
            "unresolved")
f.withheld("Code files: how a session with unresolved inputs changes the count of the sessions after it, outside the "
           "reconciliation table (SPEC 4.10 rule 7, case A; F-B12).")

# ================================================================ S-19

f = fixture("S-19", "A stop or a target with nothing after the entry's bar")
AMB = "ambiguous_bar"
SW = {1: "long", -1: "short"}
NEVER = "Never passed over for the scheduled exit, whose price would be this bar's close, %s (VAL 3, assertion 7; IC-83). "
SAYS = {"stop": "The bar reaches the stop, %s: a resting order, filled at its own level in the entry's bar. " + NEVER,
        "target": "The bar trades through the target, %s: a resting order, filled at its own level in the entry's bar. " + NEVER,
        "both": "The bar reaches the stop and trades through the target: the stop comes first, at %s, flagged ambiguous_bar. " + NEVER}
KIND = {"stop": "the bar reaches the stop", "target": "the bar reaches the target", "both": "the bar reaches both",
        "neither": "the bar reaches neither"}


def level(how, stop, target, close):
    """Exit reference, exit type, stop reference, flags, leg and text, for the outcome the case states."""
    if how == "target":
        return target, "target", None, [], "none", SAYS[how] % (target, close)
    return stop, "stop", LVL, [AMB] if how == "both" else [], "s_stop", SAYS[how] % (stop, close)


# ---- bar 09:35 is the last bar of the day: the paper files and E0
ONLY = "Bars 09:36 to 15:59 are missing, every one G-notrade. "
P35 = {1: ("100.50", "115.50", "T = 100.50 + 10 x 1.50 = 115.50. "), -1: ("99.50", "84.50", "T = 99.50 - 10 x 1.50 = 84.50. ")}
B35 = {(1, "stop"): ("100.50", "100.90", "98.80", "100.20"), (-1, "stop"): ("99.50", "101.00", "99.10", "99.70"),
       (1, "target"): ("100.50", "115.60", "100.30", "114.00"), (-1, "target"): ("99.50", "99.70", "84.40", "86.00"),
       (1, "both"): ("100.50", "115.60", "98.80", "101.00"), (-1, "both"): ("99.50", "101.20", "84.40", "99.00"),
       (1, "neither"): ("100.50", "100.90", "100.10", "100.75"), (-1, "neither"): ("99.50", "99.90", "99.00", "99.25")}
RP = {"stop": ("-1.501", "-249.166"), "both": ("-1.501", "-249.166"), "target": ("14.999", "2489.834")}
R0 = {"stop": ("-1.527", "-305.4"), "both": ("-1.527", "-305.4"), "target": ("14.983", "2996.6")}
IN0 = {1: "100.51", -1: "99.49"}
OUT = {(1, "stop"): "98.99", (-1, "stop"): "101.01", (1, "both"): "98.99", (-1, "both"): "101.01"}


def bar_says(row):
    return "opens at %s, high %s, low %s, and closes at %s. " % tuple(row)


def only_0935(side, row):
    return dict(days={A2: aday(AL if side == 1 else AS, [], {"09:35": row})}, gaps=gaps_(A2, ("09:36-15:59", GN)))


for how in ("stop", "target", "both", "neither"):
    for side in (1, -1):
        row, stop, (px, tg, tw) = B35[side, how], SIDES[side][0], P35[side]
        f.acase("A: %s, only bar 09:35, %s" % (SW[side], KIND[how]), (PV if how == "neither" else NX % "7a") + "Stop %s. Bar 09:35 "
                % stop + bar_says(row) + ONLY, **only_0935(side, row))
        if how == "neither":
            out, rpp, np_, r0, n0 = ("100.74", "0.249", "41.334", "0.223", "44.6") if side == 1 else \
                ("99.26", "0.249", "41.334", "0.223", "44.6")
            w = tw + W7A + "Minutes 09:36 to 15:58 pass with the position open: carried_through_notrade. "
            a_paper(w + "166 = floor(250/1.50).", [ap((side, 166, stop, px, "09:35", row[3], "scheduled", None), px, row[3], rpp, np_,
                                                      flags=[CN, SC], xc=CBS)], side, px)
            a_exec(ra(lvl="E0"), "E0, S1. " + w + "200 = 250/1.25.",
                   [ax((side, 200, stop, px, "09:35", row[3], "scheduled", None), IN0[side], out, r0, n0, "s_out", flags=[CN, SC],
                       eb="09:35", lvl="E0", xc=CBS)], side, [oa(side, "09:35", px, lvl="E0")])
            continue
        xr, xt, sxr, fl, leg, w = level(how, stop, tg, row[3])
        w = tw + w + "A gap after the position has closed has no effect (SPEC 2.6). "
        t = (side, 166, stop, px, "09:35", xr, xt, sxr)
        a_paper(w + "166 = floor(250/1.50).", [ap(t, px, xr, *RP[how], flags=fl)], side, px)
        t = (side, 200) + t[2:]
        a_exec(ra(lvl="E0"), "E0, S1. " + w + "200 = 250/1.25." + (" The target order pays no slippage." if how == "target" else ""),
               [ax(t, IN0[side], OUT.get((side, how), xr), *R0[how], leg, flags=fl, eb="09:35", lvl="E0")], side,
               [oa(side, "09:35", px, lvl="E0")])

# the bar trades at the target and not through it
AT = {1: ("100.50", "115.50", "100.30", "114.00"), -1: ("99.50", "99.70", "84.50", "86.00")}
for side, rest, xr, x0, lit, lit0 in ((1, "115.50", "114.00", "113.99", ("13.499", "2240.834"), ("13.473", "2694.6")),
                                      (-1, "84.50", "86.00", "86.01", ("13.499", "2240.834"), ("13.473", "2694.6"))):
    row, stop, (px, tg, tw) = AT[side], SIDES[side][0], P35[side]
    f.acase("A: %s, only bar 09:35, the bar trades at the target and not through it" % SW[side], PV + "Stop %s. Bar 09:35 " % stop
            + bar_says(row) + ONLY, **only_0935(side, row))
    a_touch, a_thru = [[x for x in A_PAPER if x.endswith(e)] for e in (".touch", ".through")]
    assert len(a_touch) == len(a_thru) == 2 and len(A_PAPER) == 4
    t = ap((side, 166, stop, px, "09:35", tg, "target", None), px, tg, *RP["target"])
    f.run(a_touch, rp(), tw + "Target variant .touch: the bar's extreme equals T, and that fills it. " + NEVER % row[3]
          + "166 = floor(250/1.50).", [t], {A2: asn([t], side, stop, px, "risk")}, cell=DONE)
    w = "The bar's extreme equals T and does not pass it: no event (SPEC 1.1, 2.3). " + W7A
    t = ap((side, 166, stop, px, "09:35", xr, "scheduled", None), px, xr, *lit, flags=[CN, SC], xc=CBS)
    f.run(a_thru, rp(), tw + "Target variant .through. " + w + "166 = floor(250/1.50).", [t],
          {A2: asn([t], side, stop, px, "risk")}, cell=DONE)
    a_exec(ra(lvl="E0"), "E0, S1. " + tw + "The target needs a trade through T by at least one tick. " + w + "200 = 250/1.25.",
           [ax((side, 200, stop, px, "09:35", xr, "scheduled", None), IN0[side], x0, *lit0, "s_out", flags=[CN, SC], eb="09:35",
               lvl="E0", xc=CBS)], side, [oa(side, "09:35", px, lvl="E0")])

# ---- bar 09:36 is the last bar of the day: E1
LATER_ = "A paper file enters at bar 09:35, for which bar 09:36 is a later bar: left out here. "
F_A3 = "A paper file takes no trade at such an entry (F-A3), so it has no fill to close: left out here. "
NOEXT = "A paper file of Strategy A sends no order, so it has no extended opening (SPEC 1.1, 2.5): left out here. "
P36 = {1: ("100.60", "116.60", "T = 100.60 + 10 x 1.60 = 116.60. "), -1: ("99.40", "83.40", "T = 99.40 - 10 x 1.60 = 83.40. ")}
B36 = {(1, "stop"): ("100.60", "100.90", "98.80", "100.20"), (-1, "stop"): ("99.40", "101.00", "99.10", "99.70"),
       (1, "target"): ("100.60", "116.70", "100.30", "115.00"), (-1, "target"): ("99.40", "99.60", "83.30", "85.00"),
       (1, "both"): ("100.60", "116.70", "98.80", "101.00"), (-1, "both"): ("99.40", "101.20", "83.30", "99.00"),
       (1, "neither"): ("100.60", "100.90", "100.30", "100.75"), (-1, "neither"): ("99.40", "99.60", "99.00", "99.15")}
R1 = {"stop": ("-1.627", "-325.4"), "both": ("-1.627", "-325.4"), "target": ("15.983", "3196.6")}
IN1 = {1: "100.61", -1: "99.39"}


def e1_bars(side, bars):
    return {A2: aday(AL, [("09:35", "09:35", "100.50")], bars) if side == 1 else aday(AS, [("09:35", "09:35", "99.50")], bars)}


for how in ("stop", "target", "both", "neither"):
    for side in (1, -1):
        row, stop, (px, tg, tw) = B36[side, how], SIDES[side][0], P36[side]
        f.acase("A: %s at E1, nothing after bar 09:36, %s" % (SW[side], KIND[how]), (PV if how == "neither" else NX % "7a") + "Stop %s. "
                "Bar 09:36 " % stop + bar_says(row) + "Bars 09:37 to 15:59 are missing, every one G-notrade. " + LATER_,
                e1_bars(side, {EB: row}),
                gaps=gaps_(A2, ("09:37-15:59", GN)))
        if how == "neither":
            out, r1, n1 = ("100.74", "0.123", "24.6") if side == 1 else ("99.16", "0.223", "44.6")
            t = ax((side, 200, stop, px, EB, row[3], "scheduled", None), IN1[side], out, r1, n1, "s_out", flags=[CN, SC], xc=CBS)
            w = W7A + "Minutes 09:37 to 15:58 pass with the position open: carried_through_notrade. "
        else:
            xr, xt, sxr, fl, leg, w = level(how, stop, tg, row[3])
            t = ax((side, 200, stop, px, EB, xr, xt, sxr), IN1[side], OUT.get((side, how), xr), *R1[how], leg, flags=fl)
            w += "A gap after the position has closed has no effect (SPEC 2.6). "
        a_exec(ra(), "E1, S1. " + tw + w + "200 = 250/1.25." + (" The target order pays no slippage." if how == "target" else ""),
               [t], side, [oa(side, EB, px)])

# ---- a fill at or beyond the stop with no later bar
ATS = {(1, "at"): ("99.00", "99.60", "98.90", "99.40"), (-1, "at"): ("101.00", "101.10", "100.30", "100.50"),
       (1, "beyond"): ("98.90", "99.60", "98.70", "99.50"), (-1, "beyond"): ("101.10", "101.30", "100.40", "100.50")}
RREAL = {(1, "at"): "R_real = 99.00 - 99.00 = 0", (-1, "at"): "R_real = 101.00 - 101.00 = 0",
         (1, "beyond"): "R_real = 98.90 - 99.00 = -0.10", (-1, "beyond"): "R_real = 101.00 - 101.10 = -0.10"}
WTS = ("%s: a fill at or beyond the stop, no target, and no stop order fills. The closing order is priced in a later bar and never in "
       "the fill bar (SPEC 2.3): neither the stop's level nor the bar's close, %s, is an exit price. No later bar exists, so the case "
       "is treated as G-data (SPEC 2.5): no recorded return. ")
for how in ("at", "beyond"):
    for side in (1, -1):
        row, stop = ATS[side, how], SIDES[side][0]
        w, t = WTS % (RREAL[side, how], row[3]), (side, 200, stop, row[0])
        f.acase("A: %s at E0, a fill %s the stop, no later bar" % (SW[side], how), NX % "7a" + "Stop %s. Bar 09:35 " % stop + bar_says(row)
                + ONLY + F_A3, **only_0935(side, row))
        a_exec(ra(lvl="E0"), "E0. " + w, [a_open(t, eb="09:35", lvl="E0", flags=[THRU1])], side,
               [oa(side, "09:35", row[0], lvl="E0"), od_lost(side, "09:35:02", "09:36:00", gap_class=GN)], [DQ], "fill_reference")
        f.acase("A: %s at E1, a fill %s the stop, no later bar" % (SW[side], how), NX % "7a" + "Stop %s. Bar 09:36 " % stop + bar_says(row)
                + "Bars 09:37 to 15:59 are missing, every one G-notrade. " + LATER_,
                e1_bars(side, {EB: row}),
                gaps=gaps_(A2, ("09:37-15:59", GN)))
        a_exec(ra(), "E1. " + w, [a_open(t, flags=[THRU1])], side,
               [oa(side, EB, row[0]), od_lost(side, "09:36:02", "09:37:00", gap_class=GN)], [DQ], "fill_reference")

# ---- an extended order filled in the last regular bar
B59 = dict(B36)
B59.update({(1, "neither"): ("100.60", "101.10", "100.40", "100.80"), (-1, "neither"): ("99.40", "99.70", "98.80", "99.00")})
WX = "SG-nextbar: the order is filled at the open of bar 15:59, the next that exists. "
XO = dict(gap=GN, life="SG-nextbar", expiry="16:00:00")
for how in ("stop", "target", "neither", "beyond"):
    for side in (1, -1):
        row = ATS[side, how] if how == "beyond" else B59[side, how]
        stop, (px, tg, tw) = SIDES[side][0], P36[side]
        f.acase("A: %s, an extended fill in bar 15:59, %s" % (SW[side], KIND.get(how, "beyond the stop")), (PV if how == "neither" else
                NX % "7b") + "Stop %s. Bars 09:36 to 15:58 are missing, every one G-notrade. Bar 15:59 " % stop + bar_says(row)
                + NOEXT,
                e1_bars(side, {"15:59": row}), gaps=gaps_(A2, ("09:36-15:58", GN)))
        if how == "beyond":
            a_exec(ra(**SGN), "E1. " + WX + WTS % (RREAL[side, how], row[3]) + "The closing order's minute, 16:00, lies at the close: "
                   "gap_class none.", [a_open((side, 200, stop, row[0]), eb="15:59", flags=[THRU1])], side,
                   [oa(side, "15:59", row[0], **XO), od_lost(side, "15:59:02", "16:00:00", gap_class="none")], [DQ], "fill_reference")
            continue
        if how == "neither":
            out, r1, n1 = ("100.79", "0.173", "34.6") if side == 1 else ("99.01", "0.373", "74.6")
            t = ax((side, 200, stop, px, "15:59", row[3], "scheduled", None), IN1[side], out, r1, n1, "s_out", flags=[APX], eb="15:59")
            w = W7B + "No carried_through flag: the position was not open in the missing minutes. "
        else:
            xr, xt, sxr, fl, leg, w = level(how, stop, tg, row[3])
            t = ax((side, 200, stop, px, "15:59", xr, xt, sxr), IN1[side], OUT.get((side, how), xr), *R1[how], leg, flags=fl, eb="15:59")
        a_exec(ra(**SGN), "E1, S1. " + WX + tw + w + "200 = 250/1.25." + (" The target order pays no slippage." if how == "target" else ""),
               [t], side, [oa(side, "15:59", px, **XO)])
f.na(NB, NA7 % ("notebook file", "the rows present"))
f.na(ALL_B, "The row is about Strategy A. Strategy B has no resting stop or target; its stops are read at decisions (SPEC 4.1, 4.2).")

# ================================================================ S-20

f = fixture("S-20", "A second source that cannot be used, beside a usable one with an invalid bar")
VOLS = (("zero", 0), ("negative", -1000), ("with a fraction", 1000.5), ("true", True), ("the string \"1000\"", "1000"),
        ("null", None))
SOURCES = ((True, True, "adjusted", "is adjusted; it has a convention proof"),
           (False, False, "without a convention proof", "is unadjusted and has no convention proof"),
           (True, False, "adjusted and without a convention proof", "is adjusted and has no convention proof"))
PRICES = "open %s, high %s, low %s, close %s"
UNREAD = "A second source that cannot be used is not read at all, no price, no volume and no form of a row (IC-63). "
NOREAD = {"sound": UNREAD + "Its sound bar recovers nothing and contradicts no class: the outcome is that of no second source. ",
          "bad": UNREAD + "Its invalid bar contradicts no class: the outcome is that of no second source. ",
          "volume": UNREAD + "Its invalid volumes do not stop the loader (IC-80), and the bar at this minute recovers nothing and "
                             "contradicts no class: the outcome is that of no second source. "}
ALONE = "There is no second source. "
CLEAN = {"class": "complete", "recovered": []}


def not_reached_at_10(use):
    """Strategy A: minute 10:00 stays G-notrade, and the position is carried through it."""
    w = use + ("The class G-notrade stands: the position is carried through the minute (SPEC 2.6) and held to the close. ")
    t = ap((1, 166, "99.00", "100.50", "15:59", "101.00", "scheduled", None), "100.50", "101.00", "0.499", "82.834", flags=[CN])
    f.run(A_PAPER, rp(), w + "166 = floor(250/1.50).", [t], {A2: asn([t], 1, "99.00", "100.50", "risk")}, cell=CLEAN)
    t = ax((1, 200, "99.00", "100.60", "15:59", "101.00", "scheduled", None), "100.61", "100.99", "0.373", "74.6", "s_out",
           flags=[CN, APX])
    f.run(A_EXEC, ra(), "E1, S1. " + w + "200 = 250/1.25.", [t], {A2: asn([t], 1, "99.00", "100.25", "risk")},
          orders=[oa(1, EB, "100.60")], cell=CLEAN)
    unseen_at_10(use)


def carried_at_1030(use):
    """Strategy B: decision bar 10:29 stays G-notrade, and the price of bar 10:28 is carried."""
    w = use + ("The class G-notrade stands: the 10:30 price is carried from bar 10:28, 132.00, inside the band (SPEC 2.6). At 11:00 "
               "the price is 135.20, above UB = 134.0625: long, held to the close. ")
    dz = dict(D11, **{"10:30": QUIET["10:30"]})
    ac = {"10:00": (0, "none"), "10:30": (0, "none", [CAR]), "11:00": (0, "open_long")}
    for sid, n, net, v_ in (("B0-paper", 757, "598.787", False), ("B1-paper", 757, "598.787", True),
                            ("B2-paper", 1462, "1156.442", True)):
        t = bp((1, "10:59", "135.20", "15:59", "136.00", "scheduled"), n, "135.201", "135.999", "0.791", net)
        f.run([sid], r_paper(), w + N_STD["tP2" if n == 1462 else "tP"] + ".", [t], {T: bsn([t], [CAR])}, {T: acted(dz, ac, v_)},
              cell=CLEAN)
    t = bx((1, "11:01", "135.20", "15:59", "136.00", "scheduled"), 757, "135.21", "135.99", "0.773", "585.161")
    f.run(EXEC, xrun(T), "E1, S1. " + w + N_STD["tP"] + "; in B2-exec cap_d = 1.00 binds.", [t], {T: bsn([t], [CAR])},
          {T: acted(dz, ac)}, orders=[od("open", 1, 757, "11:00", ("11:01", "135.20"))], cell=CLEAN)
    code_at_11(use + "No row 10:29, so the listing decides next at row 10:59: 135.20 is above UB, long, and out at 136.00. The "
               "missing minute is a verified fact: resolved. ", "resolved")


def beside(place, note, day_, gap, t_, vol_, rows, bad, turn, none, sound, invalid):
    """One minute under every second source. day_: the date and its bars. rows: the sound bar and the invalid ones of S-18; bad: which
    of them. turn: which invalid volume stands at the minute itself. none, sound, invalid: the outcomes with no second source, with a
    usable sound bar and with a usable invalid one. An unusable source always gets the first."""
    d, days = day_
    rows = dict(rows)
    prev = {A2: A1, T: D[16]}[d]

    def one(name, src, second):
        name, src = "%s: %s" % (place, name), note + src
        (f.acase if d == A2 else f.case)(name, src, days, gaps=gap and [[d, t_, gap]], second=second)
    one("no second source", "There is no second source.", None)
    none(ALONE)
    one("a usable source, a sound bar", "The second source, unadjusted and with a convention proof, has the bar: " + PRICES %
        rows["sound"] + ", volume %d. " % vol_ + BADW["sound"], from_second(d, t_, rows["sound"], vol_))
    as_recovered(d, t_, rows["sound"], vol_)
    sound()
    one("a usable source, " + BADN[bad], "The second source, unadjusted and with a convention proof, has the bar: " + PRICES %
        rows[bad] + ", volume %d. " % vol_ + BADW[bad], from_second(d, t_, rows[bad], vol_))
    invalid()
    for i, (adj, proof, label, says) in enumerate(SOURCES):
        for kind, row, txt in (("sound", rows["sound"], "a sound bar"), ("bad", rows[bad], BADN[bad])):
            one("%s, %s" % (label, txt), "The second source %s. It has the bar: " % says + PRICES % row + ", volume %d. " % vol_
                + BADW["sound" if kind == "sound" else bad],
                {"adjusted": adj, "convention_proof": proof, "days": {d: {"bars": {t_: [*row, vol_]}}}})
            none(NOREAD[kind])
        k = (turn + 2 * i) % 6
        v = [VOLS[(k + j) % 6] for j in range(6)]
        px = rows["sound"]
        one("%s, invalid volumes" % label, "The second source %s. It has the bar, with sound prices: " % says + PRICES % px + ". Its "
            "volume is %s. Five more rows of the source have the same prices: 12:00, volume %s, 12:01, %s, and 16:05, %s, that day; "
            "12:00, %s, and 12:01, %s, the session before. " % tuple(q[0] for q in v),
            {"adjusted": adj, "convention_proof": proof, "days": {
                prev: {"bars": {"12:00": [*px, v[4][1]], "12:01": [*px, v[5][1]]}},
                d: {"bars": {t_: [*px, v[0][1]], "12:00": [*px, v[1][1]], "12:01": [*px, v[2][1]], "16:05": [*px, v[3][1]]}}}})
        none(NOREAD["volume"])


R10 = spoil("100.70", "100.70", "98.80", "99.40", "100.80", "98.60")
R1029 = spoil("134.80", "135.20", "134.60", "135.00", "135.40", "135.30")
AT10 = "Long, stop 99.00. Bar 10:00 is missing, %s, and no halt record covers it. "
AT1029 = "Bar 10:29 is missing, %s, and no halt record covers it. Bar 10:28 closes at 132.00. "
DAY10, DAY1029 = (A2, {A2: aday(AL, OUT3, omit=["10:00"])}), (T, {T: day(*HB)})
beside("A, minute 10:00 G-data", AT10 % GD, DAY10, GD, "10:00", 1000, R10, "zero", 0, lost_at_10,
       lambda: stopped_at_10(USED), lambda: lost_at_10(NOUSE))
beside("A, minute 10:00 G-notrade", AT10 % GN, DAY10, GN, "10:00", 1000, R10, "close", 1, not_reached_at_10,
       lambda: stopped_at_10(AGAINST), lambda: lost_at_10(LOSES))
beside("B, decision bar 10:29 G-data", AT1029 % GD, DAY1029, GD, "10:29", 1, R1029, "nan", 0, lost_at_1030,
       lambda: long_at_1030(USED), lambda: lost_at_1030(NOUSE))
beside("B, decision bar 10:29 G-notrade", AT1029 % GN, DAY1029, GN, "10:29", 1, R1029, "open", 1, carried_at_1030,
       lambda: long_at_1030(AGAINST), lambda: lost_at_1030(LOSES))
beside("B, bar 09:30 delivered with an invalid open", "The delivered bar 09:30 opens at 131.00, below its own low: high 132.50, "
       "low 131.50, close 132.00. ", (T, {T: day(*HO, bars={"09:30": BADOPEN})}), None, "09:30", 1000, OPENQ, "close", 0, not_opened,
       lambda: opened_right(USED), lambda: not_opened(NOUSE))
f.withheld("Code files: how a session with unresolved inputs changes the count of the sessions after it, outside the "
           "reconciliation table (SPEC 4.10 rule 7, case A; F-B12).")

# ================================================================ S-21

f = fixture("S-21", "More cases next to S-14 and S-19: a later bar, an extended fill, the day of case 7c, four equal prices")

# ---- a level reached in a later bar than the entry's, Strategy A
STOP_T = {1: "the low, %s, is at or below the stop, %s", -1: "the high, %s, is at or above the stop, %s"}
TGT_T = {1: "the high, %s, is above T", -1: "the low, %s, is below T"}
FIRST = {1: [("09:35", "09:35", "100.50"), ("09:36", "09:36", "100.60"), ("09:37", "13:59", "100.70")],
         -1: [("09:35", "09:35", "99.50"), ("09:36", "09:36", "99.40"), ("09:37", "13:59", "99.30")]}
B14 = {(1, "stop"): ("100.70", "100.80", "98.90", "100.30"), (-1, "stop"): ("99.30", "101.10", "99.20", "99.70"),
       (1, "target"): ("100.70", "116.70", "100.60", "115.20"), (-1, "target"): ("99.30", "99.40", "83.30", "84.80"),
       (1, "both"): ("100.70", "116.70", "98.90", "101.20"), (-1, "both"): ("99.30", "101.10", "83.30", "98.80")}
REST = {(1, "stop"): ("100.40", "101.00"), (-1, "stop"): ("99.60", "99.00"), (1, "target"): ("115.00", "114.50"),
        (-1, "target"): ("85.00", "85.50"), (1, "both"): ("101.10", "101.50"), (-1, "both"): ("98.90", "98.50")}


def decides(b_, side, how, row, stop, t_text):
    """Which bar decides and by which test. A stop is a touch; the target bars here trade through T, which is enough in every file."""
    far, near_ = (row[1], row[2]) if side == 1 else (row[2], row[1])
    st, tg = STOP_T[side] % (near_, stop), TGT_T[side] % far
    return "%sBar %s decides: %s. " % (t_text, b_, {
        "stop": st + ", and that touch is the stop's test",
        "target": tg + ", a trade through it, which meets the target's test in every file",
        "both": st + ", and " + tg + "; the stop comes first, flagged ambiguous_bar"}[how])


def out_at(how, stop, target):
    """Exit reference, type, stop reference, flags and leg of the outcome the case states."""
    return (target, "target", None, [], "none") if how == "target" else \
        (stop, "stop", LVL, [AMB] if how == "both" else [], "s_stop")


for how in ("stop", "target", "both"):
    for side in (1, -1):
        row, stop, (mid, last) = B14[side, how], SIDES[side][0], REST[side, how]
        for alone in (True, False):
            segs = FIRST[side] + ([] if alone else [("14:01", "15:58", mid), ("15:59", "15:59", last)])
            f.acase("A: %s, %s in bar 14:00, %s" % (SW[side], {"stop": "the stop", "target": "the target", "both": "both levels"}[how],
                    "nothing after it" if alone else "ordinary bars after it"), "Next to the cases of IC-83 (provisional, not approved): "
                    "the level is reached in a later bar than the entry's. Stop %s. Bars 09:35 to 13:59 reach no level. Bar 14:00 " % stop
                    + bar_says(row) + ("Bars 14:01 to 15:59 are missing, every one G-notrade." if alone else
                                       "Bars 14:01 to 15:58 are at %s and bar 15:59 at %s." % (mid, last)),
                    {A2: aday(AL if side == 1 else AS, segs, {"14:00": row})}, gaps=gaps_(A2, ("14:01-15:59", GN)) if alone else None)
            w = ("The bar is also the latest one, and its close, %s, would be the carried scheduled exit: the level comes first (VAL 3, "
                 "assertion 7; IC-83). " % row[3]) if alone else \
                ("The scheduled exit, at the close of bar 15:59, %s, comes too late: the position is closed. " % last)
            for lvl, bars_ in ((None, P35), ("E0", P35), ("E1", P36)):
                px, tg, tw = bars_[side]
                xr, xt, sxr, fl, leg = out_at(how, stop, tg)
                say_ = decides("14:00", side, how, row, stop, tw)
                if lvl is None:
                    a_paper(say_ + "SPEC 1.1. " + w + "166 = floor(250/1.50).",
                            [ap((side, 166, stop, px, "14:00", xr, xt, sxr), px, xr, *RP[how], flags=fl)], side, px)
                    continue
                eb = {"E0": "09:35", "E1": EB}[lvl]
                a_exec(ra(lvl=lvl), lvl + ", S1. " + say_ + "SPEC 2.3. " + w + "200 = 250/1.25." +
                       (" The target order pays no slippage." if how == "target" else ""),
                       [ax((side, 200, stop, px, "14:00", xr, xt, sxr), {"E0": IN0, "E1": IN1}[lvl][side], OUT.get((side, how), xr),
                           *{"E0": R0, "E1": R1}[lvl][how], leg, flags=fl, eb=eb, lvl=lvl)], side, [oa(side, eb, px, lvl=lvl)])

# ---- an extended fill in the last regular bar, Strategy A
AT59 = {1: ("100.60", "116.60", "100.30", "115.00"), -1: ("99.40", "99.60", "83.40", "85.00")}
for name, bars_ in (("both levels", {s: B36[s, "both"] for s in (1, -1)}), ("the target, not through it", AT59),
                    ("a fill at the stop", {s: ATS[s, "at"] for s in (1, -1)})):
    for side in (1, -1):
        row, stop, (px, tg, tw) = bars_[side], SIDES[side][0], P36[side]
        f.acase("A: %s, an extended fill in bar 15:59, %s" % (SW[side], name), (PV if name.startswith("the target") else NX % "7b")
                + "Stop %s. Bars 09:36 to 15:58 are missing, every one G-notrade. Bar 15:59 " % stop + bar_says(row) + NOEXT,
                e1_bars(side, {"15:59": row}), gaps=gaps_(A2, ("09:36-15:58", GN)))
        if name.startswith("a fill"):
            a_exec(ra(**SGN), "E1. " + WX + "Bar 15:59 decides by its open, the fill. " + WTS % (RREAL[side, "at"], row[3])
                   + "The closing order's minute, 16:00, lies at the close: gap_class none.",
                   [a_open((side, 200, stop, row[0]), eb="15:59", flags=[THRU1])], side,
                   [oa(side, "15:59", row[0], **XO), od_lost(side, "15:59:02", "16:00:00", gap_class="none")], [DQ], "fill_reference")
            continue
        if name == "both levels":
            t = ax((side, 200, stop, px, "15:59", stop, "stop", LVL), IN1[side], OUT[side, "both"], *R1["both"], "s_stop", flags=[AMB],
                   eb="15:59")
            w = decides("15:59", side, "both", row, stop, tw) + "SPEC 2.3. " + NEVER % row[3]
        else:
            t = ax((side, 200, stop, px, "15:59", row[3], "scheduled", None), IN1[side], {1: "114.99", -1: "85.01"}[side], "14.373",
                   "2874.6", "s_out", flags=[APX], eb="15:59")
            w = tw + ("Bar 15:59 decides: its %s equals T, and the target of an -exec file needs a trade through T by at least one tick "
                      "(SPEC 2.3), so by the file's own test it reached neither level. " % {1: "high", -1: "low"}[side]) + W7B
        a_exec(ra(**SGN), "E1, S1. " + WX + w + "200 = 250/1.25.", [t], side, [oa(side, "15:59", px, **XO)])

# ---- the day of case 7c, Strategy B
PC_ = {1: "135.00", -1: "129.00"}
WB = {1: "135.00 at 10:28 is above UB = 134.0625", -1: "129.00 at 10:28 is below LB = 129.9375"}


def day7c(side, fill, *after):
    """Inside the band to 10:27, bar 10:28 outside it, nothing to 10:58, the fill bar 10:59, then the bars given."""
    return [Q58, ("10:28", "10:28", PC_[side], 1), ("10:59", "10:59", fill, 1), *after]


def at11(segs, side, close, *rest):
    """The 10:30 decision opens, at the carried price; the 11:00 decision closes or, in B0-paper, holds."""
    op = ("10:30", PC_[side], 0, "open_long" if side == 1 else "open_short", [CAR])
    return (told(segs, op, ("11:00", close, side, "close"), *[(t_, p, 0, "none", fl) for t_, p, fl in rest]),
            told(segs, op, ("11:00", close, side, "none"), *[(t_, p, side, "none", fl) for t_, p, fl in rest]))


def stop7c(side, close, who):
    """Why the 11:00 decision closes."""
    return "The 11:00 price is the close of bar 10:59, %s: inside the band and %s. %s. " % (close, {
        1: "below the long stop, max(UB, VWAP), which is at least 134.0625",
        -1: "above the short stop, min(LB, VWAP), which is at most 129.9375"}[side], who)


BY_X = "A .text file closes on the stop, a .code file because its signal is 0"
BY_P = "B1-paper and B2-paper close on the stop"
AT11 = "Bar 10:59 decides, by its close at the 11:00 decision. "
EXT = "SG-nextbar: %s at 10:30 by the carried price (%s), filled at the open of bar 10:59, the next that exists. "
NO7C = ("An -exec file prices its closing order after the decision, at the open of bar %s. That bar is not the fill bar, so no exit is "
        "in the entry's bar: there is no case 7c. ")
for side, fill, r0, r1, rl, sig, b0, e0, e1 in (
        (1, ("134.90", "135.00", "133.10", "133.20"), "133.30", "133.50", "133.80",
         ("134.901", "133.199", "-1.709", "-1293.713", "-2498.558"), ("134.901", "133.799", "-1.109", "-839.513"),
         ("134.91", "133.29", "-1.627", "-1231.639"), ("134.91", "133.49", "-1.427", "-1080.239")),
        (-1, ("129.20", "131.10", "129.10", "131.00"), "130.90", "130.80", "130.60",
         ("129.199", "131.001", "-1.809", "-1369.413", "-2644.758"), ("129.199", "130.601", "-1.409", "-1066.613"),
         ("129.19", "130.91", "-1.727", "-1307.339"), ("129.19", "130.81", "-1.627", "-1231.639"))):
    segs = day7c(side, fill, ("11:00", "11:00", r0, 1), ("11:01", "15:58", r1, 1), ("15:59", "15:59", rl, 1))
    f.case("B: the day of case 7c, %s" % SW[side], PV + "Bar 10:28 closes at %s. Bars 10:29 to 10:58 are missing, every one G-notrade. "
           "Bar 10:59 " % PC_[side] + bar_says(fill) + "Bar 11:00 opens at %s, bar 11:01 at %s; bar 15:59 closes at %s." % (r0, r1, rl),
           {T: bday(segs)}, gaps=gaps_(T, ("10:29-10:58", GN)))
    dc_, dh = at11(segs, side, fill[3], ("11:30", r1, []))
    w = EXT % (SW[side], WB[side])
    b_paper(r_paper(**SGN), w + AT11 + stop7c(side, fill[3], BY_P) + W7C + "B0-paper has no stop and holds: bar 15:59 "
            "decides, by its close.",
            [((side, "10:59", fill[0], "10:59", fill[3], "signal"),) + sig + (LATE,)], dc_, [CAR],
            b0=([((side, "10:59", fill[0], "15:59", rl, "scheduled"),) + b0 + (None, LATE)], dh))
    for lv, xb, xr, lit in (("E0", "11:00", r0, e0), ("E1", "11:01", r1, e1)):
        b_exec(xrun(T, lvl=lv, **SGN), lv + ", S1. " + w + stop7c(side, fill[3], BY_X) + "Bar %s decides the price, by its open. " % xb
               + NO7C % xb + "757 = floor(100000/132); cap_d = 1.00 in B2-exec.",
               [bx((side, "10:59", fill[0], xb, xr, "signal"), 757, *lit, lvl=lv, ec=NBO)],
               [late(side, 757, "10:59", fill[0], tau="10:30", lvl=lv), od("close", side, 757, "11:00", (xb, xr), lvl=lv)], dc_, [CAR])
    segs = day7c(side, fill)
    f.case("B: the day of case 7c, %s, nothing after the fill bar" % SW[side], PV + "Bar 10:28 closes at %s. Bars 10:29 to 10:58 and 11:00 "
           "to 15:59 are missing, every one G-notrade. Bar 10:59 " % PC_[side] + bar_says(fill), {T: bday(segs)},
           gaps=gaps_(T, ("10:29-10:58", GN), ("11:00-15:59", GN)))
    dc_, dh = at11(segs, side, fill[3], *[(t_, fill[3], [CAR]) for t_ in LATER[1:]])
    b_paper(r_paper(**SGN), w + AT11 + stop7c(side, fill[3], BY_P) + W7C + "B0-paper has no stop and holds. Bar 10:59 "
            "is then the latest existing bar, and its close is the carried scheduled exit: case 7a. The later "
            "decisions carry %s." % fill[3],
            [((side, "10:59", fill[0], "10:59", fill[3], "signal"),) + sig + (LATE,)], dc_, [CAR],
            b0=([((side, "10:59", fill[0], "10:59", fill[3], "scheduled"),) + sig[:4] + (None, dict(CARR, **LATE))], dh))
    for lv in ("E0", "E1"):
        t = bopen(side, 757, "10:59", fill[0])
        b_exec(xrun(T, lvl=lv, **SGN), lv + ". " + w + stop7c(side, fill[3], BY_X) + "No bar decides the price: the closing "
               "order looks for a bar from its own minute on and finds none in the session. The case is treated as G-data (SPEC 2.5): no "
               "recorded return, and the close of the fill bar, %s, is not used. Modelling stops at the 11:00 decision, "
               "and later ones have no record (IC-77)."
               % fill[3], [t], [late(side, 757, "10:59", fill[0], tau="10:30", lvl=lv),
                                od("close", side, 757, "11:00", outcome=DQ, gap=GN, lvl=lv)],
               told(segs, ("10:30", PC_[side], 0, "open_long" if side == 1 else "open_short", [CAR]), ("11:00", fill[3], side, "close")),
               [CAR, DQ], ["fill_reference"])

# ---- the entry's bar has four equal prices
EQ = ("Four equal prices, %s: the bar is treated like any other. The entry's price and the exit's price are equal, and the trade loses its "
      "costs. The bar does not show how many trades the minute held. ")
NEITHER = "It lies between the stop, %s, and T, and reaches neither. "
FOURP = "four equal prices, %s. "


def four(px):
    return (px,) * 4


for side in (1, -1):
    stop, (px, tg, tw), (p1, t1, tw1) = SIDES[side][0], P35[side], P36[side]
    f.acase("7a, A: %s, bar 09:35 with four equal prices" % SW[side], PV + "Stop %s. Bar 09:35 has " % stop + FOURP % px + ONLY,
            **only_0935(side, four(px)))
    w = tw + "Bar 09:35 decides, as the latest existing bar, by its close. " + NEITHER % stop + W7A + EQ % px
    a_paper(w + "166 = floor(250/1.50).", [ap((side, 166, stop, px, "09:35", px, "scheduled", None), px, px, "-0.001", "-0.166",
                                              flags=[CN, SC], xc=CBS)], side, px)
    a_exec(ra(lvl="E0"), "E0, S1. " + w + "200 = 250/1.25.",
           [ax((side, 200, stop, px, "09:35", px, "scheduled", None), IN0[side], {1: "100.49", -1: "99.51"}[side], "-0.027", "-5.4",
               "s_out", flags=[CN, SC], eb="09:35", lvl="E0", xc=CBS)], side, [oa(side, "09:35", px, lvl="E0")])
    f.acase("7a, A: %s at E1, bar 09:36 with four equal prices" % SW[side], PV + "Stop %s. Bar 09:36 has " % stop + FOURP % p1
            + "Bars 09:37 to 15:59 are missing, every one G-notrade. " + LATER_, e1_bars(side, {EB: four(p1)}),
            gaps=gaps_(A2, ("09:37-15:59", GN)))
    x1 = {1: "100.59", -1: "99.41"}[side]
    a_exec(ra(), "E1, S1. " + tw1 + "Bar 09:36 decides, as the latest existing bar, by its close. " + NEITHER % stop + W7A + EQ % p1
           + "200 = 250/1.25.", [ax((side, 200, stop, p1, EB, p1, "scheduled", None), IN1[side], x1, "-0.027", "-5.4", "s_out",
                                    flags=[CN, SC], xc=CBS)], side, [oa(side, EB, p1)])
    f.acase("7b, A: %s, bar 15:59 with four equal prices" % SW[side], PV + "Stop %s. Bars 09:36 to 15:58 are missing, every one "
            "G-notrade. Bar 15:59 has " % stop + FOURP % p1 + NOEXT, e1_bars(side, {"15:59": four(p1)}),
            gaps=gaps_(A2, ("09:36-15:58", GN)))
    a_exec(ra(**SGN), "E1, S1. " + WX + tw1 + "Bar 15:59 decides, as the last regular bar, by its close. " + NEITHER % stop + W7B + EQ % p1
           + "200 = 250/1.25.", [ax((side, 200, stop, p1, "15:59", p1, "scheduled", None), IN1[side], x1, "-0.027", "-5.4", "s_out",
                                    flags=[APX], eb="15:59")], side, [oa(side, "15:59", p1, **XO)])

LOSS, LOSSX = ("-0.009", "-6.813", "-13.158"), ("-0.027", "-20.439")
for side, px, ins, xs in ((1, "135.20", ("135.201", "135.199"), ("135.21", "135.19")),
                          (-1, "128.80", ("128.799", "128.801"), ("128.79", "128.81"))):
    for case_, bar_, gp, cw, kw in (
            ("7a", "15:45", (("15:29-15:44", GN), ("15:46-15:59", GN)), W7A + "The entry is an open here, in the paper files too. ", CARR),
            ("7b", "15:59", (("15:29-15:58", GN),), W7B, {})):
        segs = end_day(PC_[side], (bar_, bar_, four(px), 1))
        f.case("%s, B: %s, bar %s with four equal prices" % (case_, SW[side], bar_), PV + "Bar 15:28 closes at %s. Bars %s are missing, "
               "every one G-notrade. Bar %s has " % (PC_[side], " and ".join(g[0].replace("-", " to ") for g in gp), bar_) + FOURP % px,
               {T: bday(segs)}, gaps=gaps_(T, *gp))
        ds = at1530(segs, PC_[side], side)
        w = ("SG-nextbar: %s at 15:30 by the carried price, filled at the open of bar %s, the next that exists. Bar %s decides, by its "
             "close: it is the %s bar. " % (SW[side], bar_, bar_, "latest existing" if case_ == "7a" else "last regular")) + cw + EQ % px
        r_ = (side, bar_, px, bar_, px, "scheduled")
        b_paper(r_paper(**SGN), w, [(r_,) + ins + LOSS + (dict(kw, **LATE),)], ds, [CAR])
        for lv in ("E1", "E0"):
            b_exec(xrun(T, lvl=lv, **SGN), lv + ", S1. " + w, [bx(r_, 757, *xs, *LOSSX, lvl=lv, ec=NBO, **(kw or dict(flags=[APX])))],
                   [late(side, 757, bar_, px, lvl=lv)], ds, [CAR])

segs = [QUIET10, ("10:29", "10:29", four("135.00"), 1)]
f.case("7a, B paper: long, bar 10:29 with four equal prices", PV + "Bar 10:29 has " + FOURP % "135.00" + "Bars 10:30 to 15:59 are missing, "
       "every one G-notrade. An -exec file has no bar to fill at: left out here.", {T: bday(segs)}, gaps=gaps_(T, ("10:30-15:59", GN)))
b_paper(r_paper(), "At the settings of record. Bar 10:29 decides, by its close. It is the entry's bar and the latest existing one. " + W7A
        + "The entry and the exit are both read from the close of the bar, whatever its other prices (IC-83). They are equal, and the "
        "trade loses its costs. The later decisions carry 135.00 and hold.",
        [((1, "10:29", "135.00", "10:29", "135.00", "scheduled"), "135.001", "134.999") + LOSS + (CARR,)], hold(segs, 1, "135.00"), [CAR])
segs = [QUIET10, ("10:29", "10:29", "129.00", 1), ("10:30", "10:30", "128.90", 1), ("10:31", "10:31", four("128.80"), 1)]
f.case("7a, B -exec: short, bar 10:31 with four equal prices", PV + "Bar 10:29 closes at 129.00. Bar 10:31 has " + FOURP % "128.80"
       + "Bars 10:32 to 15:59 are missing, every one G-notrade. A paper file enters at bar 10:29, for which these are later "
       "bars: left out here.",
       {T: bday(segs)}, gaps=gaps_(T, ("10:32-15:59", GN)))
b_exec(xrun(T), "E1, S1, at the settings of record. Bar 10:31 decides, as the latest existing bar, by its close. " + W7A + EQ % "128.80",
       [bx((-1, "10:31", "128.80", "10:31", "128.80", "scheduled"), 757, "128.79", "128.81", *LOSSX, **CARR)],
       [od("open", -1, 757, "10:30", ("10:31", "128.80"))], hold(segs, -1, "128.80", first="129.00"), [CAR])

for side, px, r0, r1, rl, ins, b0, e0, e1 in (
        (1, "133.00", "133.10", "133.20", "133.40", ("133.001", "132.999"), ("133.001", "133.399", "0.391", "295.987"),
         ("133.01", "133.09", "0.073", "55.261"), ("133.01", "133.19", "0.173", "130.961")),
        (-1, "131.00", "130.90", "130.80", "130.60", ("130.999", "131.001"), ("130.999", "130.601", "0.391", "295.987"),
         ("130.99", "130.91", "0.073", "55.261"), ("130.99", "130.81", "0.173", "130.961"))):
    segs = day7c(side, four(px), ("11:00", "11:00", r0, 1), ("11:01", "15:58", r1, 1), ("15:59", "15:59", rl, 1))
    f.case("7c, B: %s, bar 10:59 with four equal prices" % SW[side], PV + "Bar 10:28 closes at %s. Bars 10:29 to 10:58 are missing, "
           "every one G-notrade. Bar 10:59 has " % PC_[side] + FOURP % px + "Bar 11:00 opens at %s, bar 11:01 at %s; bar 15:59 closes "
           "at %s." % (r0, r1, rl), {T: bday(segs)}, gaps=gaps_(T, ("10:29-10:58", GN)))
    dc_, dh = at11(segs, side, px, ("11:30", r1, []))
    w = EXT % (SW[side], WB[side])
    b_paper(r_paper(**SGN), w + AT11 + stop7c(side, px, BY_P) + W7C + EQ % px + "B0-paper has no "
            "stop and holds: bar 15:59 decides, by its close, and that is no case of IC-83.",
            [((side, "10:59", px, "10:59", px, "signal"),) + ins + LOSS + (LATE,)], dc_, [CAR],
            b0=([((side, "10:59", px, "15:59", rl, "scheduled"),) + b0 + (None, LATE)], dh))
    for lv, xb, xr, lit in (("E0", "11:00", r0, e0), ("E1", "11:01", r1, e1)):
        b_exec(xrun(T, lvl=lv, **SGN), lv + ", S1. " + w + stop7c(side, px, BY_X) + "Bar %s decides the price, by its open. " % xb
               + NO7C % xb
               + "757 = floor(100000/132); cap_d = 1.00 in B2-exec.",
               [bx((side, "10:59", px, xb, xr, "signal"), 757, *lit, lvl=lv, ec=NBO)],
               [late(side, 757, "10:59", px, tau="10:30", lvl=lv), od("close", side, 757, "11:00", (xb, xr), lvl=lv)], dc_, [CAR])
f.na(NB, NA7 % ("notebook file", "the rows present"))
f.na(CODE, NA7 % ("code file", "the rows present, with no order lifetime (SPEC 4.10)"))

if __name__ == "__main__":
    for f in FX:
        f.write()
    print("%d fixture files written" % len(FX))
