#!/usr/bin/env python3
"""Supplementary fixtures S-1 to S-12: hand-built bars, hand-worked expected outputs.

Prototype, provisional configuration. Synthetic data only.

    python3 fixtures/build_S.py         writes fixtures/S/S-1.json ... S-12.json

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
RUN_FOUR = dict(zip(("s_in", "s_out", "s_stop", "c"), FOUR), scenario="fixture")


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
    out = {"segments": [[a, z, p, 1000] for a, z, p in segs], "bars": dict(five)}
    for k, v in (bars or {}).items():
        out["bars"][k] = list(v) + [1000]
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
                NBO if lvl == "E1" else IDZ, xc, flags, A, net is not None), ep, xp, rps, net)
    if adv:
        ref, px, an = adv
        assert F(px) == F(ref) - side * F(cost[2])
        if an is not None:
            assert F(an) == sh * (side * (F(px) - F(ep)) - 2 * F(cost[3]))
        t.update(adv_exit_ref=F(ref), adv_exit_price=F(px), adv_net=None if an is None else F(an))
        t["_why"] += " (SX-adv %s%s)" % (px, "" if an is None else ", net " + an)
    return t


def an(which, row, level, target, move, net, A=25000.0, date=A2, flags=()):
    """Notebook file, doubles in the coded order. level and target are the rebuilt stop and
    target, stated to the last digit; the exit reference is the level when the stop is hit."""
    side, sh, stop, er, xb, xr, xt, sxr = row
    e, s = float(er), float(stop)
    ratio = abs(s / e - 1)
    lv = e * (1 - ratio) if side == 1 else e * (1 + ratio)
    tg = e * (1 + 10.0 * ratio) if side == 1 else e * (1 - 10.0 * ratio)
    assert repr(lv) == level and repr(tg) == target, (lv, tg)
    q = min(A * 0.01 / (e * ratio), 4 * A / e)
    assert math.floor(q) == sh, q
    x = lv if sxr == "resting_level" else float(xr)
    mv = x - e if side == 1 else e - x
    n = sh * mv - sh * 0.0005 * 2
    assert near(mv, move) and near(n, net), (mv, n)
    return {"date": date, "side": side, "shares": sh, "entry_bar": "09:35", "entry_ref": e,
            "entry_price": e, "entry_class": IDZ, "stop": lv,
            "target": tg if which == "A-nb2026" else None, "exit_bar": xb, "exit_ref": x,
            "exit_price": x, "exit_class": IDZ, "exit_type": xt, "stop_exit_ref": sxr,
            "result_per_share": mv - 0.001, "net": n, "flags": sorted(flags), "_ratio": ratio,
            "_why": "%s: in %s, out %r, x %d less commission = %s"
                    % ("long" if side == 1 else "short", er, x, sh, net)}


def a_open(row, date=A2, eb="09:36", lvl="E1", cost=S1):
    """An A trade whose outcome is unknown: the entry, and null in every exit field."""
    side, sh, stop, er = row
    paper = lvl == "paper"
    t = _at(date, side, sh, stop, eb, er, eb, er, None, None,
            ("0" if paper else cost[0], "0", "0"), NBO if lvl == "E1" else IDZ, None, (), 25000, False)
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


def xrun(first, lvl="E1", cost="S1", margin="M-1x", dl=("1", "0", "1", "1"), lam=None, **ov):
    """The run of an -exec file. cost and margin: a scenario name, or the whole object."""
    r = {"first": first, "entry_level": lvl, "delays": dict(zip(("feed", "wait", "proc", "tx"), dl)),
         "cost": dict(cost) if isinstance(cost, dict) else {"scenario": cost},
         "margin": dict(margin) if isinstance(margin, dict) else {"scenario": margin}}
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

def bx(row, sh, ep, xp, rps, net, cost=S1, date=T, lvl="E1", flags=None, xc=None):
    """-exec file. Entry orders pay s_in; signal and scheduled exits pay s_out (SPEC 5.1)."""
    side, eb, er, xb, xr, xt = row
    e, x = F(er) + side * F(cost[0]), F(xr) - side * F(cost[1])
    rp_ = side * (x - e) - 2 * F(cost[3])
    ec = {"E0": IDZ, "E1": NBO}[lvl]
    return say({"date": date, "side": side, "shares": sh, "entry_bar": eb, "entry_ref": F(er),
                "entry_price": e, "entry_class": ec, "exit_bar": xb, "exit_ref": F(xr),
                "exit_price": x, "exit_class": xc or {"signal": ec, "scheduled": SCH}[xt],
                "exit_type": xt, "result_per_share": rp_,
                "net": None if sh is None or net is None else sh * rp_,
                "flags": sorted(flags if flags is not None
                                else {"signal": [], "scheduled": [APX]}[xt])}, ep, xp, rps, net)


def bp(row, sh, ep, xp, rps, net, date=T, flags=(), xc=IDP):
    return say(b1.tp(row, sh, date=date, flags=flags, xc=xc), ep, xp, rps, net)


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
    """The Strategy B runs of a fixture, for the typing check of build_B1. No fixture here
    recovers a bar, so the second source is left out of the bars the literals are read from."""

    def __init__(self, fx):
        self.o = fx.o
        self.raw = [(n, {k: v for k, v in i.items() if k != "second"},
                     [r for r in runs if r[0][0] in ALL_B]) for n, i, runs in fx.raw]


def audit(fx):
    """Each literal price against the bar it names. Finds typing errors; decides nothing."""
    b1.audit(_Part(fx))
    for name, inp, runs in fx.raw:
        bars = {(r[0], r[1]): r[2:] for r in ff.expand(inp)["primary"]}
        for specs, run, e in runs:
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
    f.run(A_EXEC, ra(cost=RUN_FOUR), W2 + R2 + why, [t], {A2: asn([t], side, stop, pref, "risk")},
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
    f.run(X1, xrun(T, cost=RUN_FOUR), why, tr, {T: bsn(tr, **base("132.00", "132.00"))},
          {T: acted(ds, acts)}, orders=oo)
    f.run(X2, xrun(T, cost=RUN_FOUR), why, tr,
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
f.q("size_rule when the two terms are equal. IC-30 gives the test (cap strictly smaller than risk) for the "
    "flag cap_bound; its heading, 'Which rule set the size', and row S-8 read it as the test for size_rule "
    "too, which gives risk. SPEC 0.3 speaks only of 'the smaller term'. Written as risk. One sentence in "
    "IC-30 naming size_rule would close it.")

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

f = fixture("S-12", "Refused costs and margins, and one Grid set that is allowed")


def grid(a, b_, s, c):
    return {"scenario": "Grid", "s_in": a, "s_out": b_, "s_stop": s, "c": c}


def free(a, b_, s, c):
    return dict(grid(a, b_, s, c), scenario="fixture")


NC, NM = "cost_not_defined", "margin_not_defined"
BAD = [({"cost": grid("0.0075", "0.0075", "0.01", "0.0035")}, NC,
        "Grid: 0.0075 is not a level of VAL 5 for s_in and s_out."),
       ({"cost": grid("0.01", "0.01", "0.04", "0.0035")}, NC, "Grid: 0.04 is not a level for s_stop."),
       ({"cost": grid("0.01", "0.01", "0.01", "0.001")}, NC,
        "Grid: 0.001 is neither the file's paper commission nor 0.0035 nor 0.005."),
       ({"cost": grid("0.01", "0.02", "0.01", "0.0035")}, NC,
        "Grid: both are levels, but the grid has s_in = s_out."),
       ({"cost": free("0.01", "-0.005", "0.01", "0.0035")}, NC, "fixture: s_out is below zero."),
       ({"cost": free("0.01", "0.01", "0.01", "-0.001")}, NC, "fixture: c is below zero."),
       ({"margin": {"scenario": "fixture", "long": "four", "short": "2"}}, NM,
        "fixture margin: the long cap is not a number."),
       ({"margin": {"scenario": "fixture", "long": "2", "short": "NaN"}}, NM,
        "fixture margin: the short cap is not a number."),
       ({"margin": {"scenario": "fixture", "long": "0", "short": "2"}}, NM,
        "fixture margin: a cap of zero; both must be above zero."),
       ({"margin": {"scenario": "fixture", "long": "2", "short": "0"}}, NM,
        "fixture margin: a cap of zero on the short side."),
       ({"cost": {"scenario": "S1", "s_in": "0.01"}}, NC, "An extra key in cost beside S1."),
       ({"cost": dict(grid("0.01", "0.01", "0.01", "0.0035"), f="0")}, NC,
        "An extra key in cost beside the four of Grid."),
       ({"margin": {"scenario": "M-1x", "long": "1.00"}}, NM, "An extra key in margin (IC-87).")]
f.acase("Strategy A", "The day of S-1, long, stopped out at 99.00.", {A2: aday(AL, OUT3, STOPL)})
for ch, why_, w in BAD:
    f.run(A_EXEC, ra(**ch), w, refusal=why_)
row = (1, 200, "99.00", "100.60", "11:00", "99.00", "stop", LVL)
for c_, lits in (("0.005", ("100.6025", "98.97", "-1.6425", "-328.5")),
                 ("0.0005", ("100.6025", "98.97", "-1.6335", "-326.7"))):
    g = grid("0.0025", "0.0025", "0.03", c_)
    t = ax(row, *lits, leg="s_stop", cost=("0.0025", "0.0025", "0.03", c_))
    f.run(A_EXEC, ra(cost=g), "Allowed: 0.0025 for s_in and s_out, 0.03 for s_stop, c = %s%s. The entry pays "
          "0.0025, the stop 0.03." % (c_, ", the file's own paper commission" if c_ == "0.0005" else ""),
          [t], {A2: asn([t], 1, "99.00", "100.25", "risk")})
f.case("Strategy B", "Long at 10:30, held to the close.", {T: day(*LH)})
for ch, why_, w in BAD + [({"cost": grid("0.01", "0.01", "0.01", "0.0005")}, NC,
                           "Grid: 0.0005 is the paper commission of Strategy A. This file's own is "
                           "0.0035.")]:
    f.run(EXEC, xrun(T, **ch), w, refusal=why_)
t = bx((1, "10:31", "135.20", "15:59", "136.00", "scheduled"), 757, "135.2025", "135.9975", "0.785",
       "594.245", cost=("0.0025", "0.0025", "0.03", "0.005"))
f.run(EXEC, xrun(T, cost=grid("0.0025", "0.0025", "0.03", "0.005")), "Allowed. Entry and scheduled exit pay "
      "0.0025; s_stop = 0.03 is not paid.", [t], {T: bsn([t])})
f.na(A_PAPER + NB + PAPER + CODE, "The file has neither a cost scenario nor a margin scenario; a run that "
     "gives it one is refused under IC-79.")

if __name__ == "__main__":
    for f in FX:
        f.write()
    print("%d fixture files written" % len(FX))
