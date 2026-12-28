#!/usr/bin/env python3
"""Strategy A fixtures: hand-built synthetic bars and hand-worked expected outputs.

Prototype, provisional configuration. Synthetic data only. Not a research result.

    python3 fixtures/build_A.py          writes fixtures/A/A-1.json ... A-53.json, A-Q1.json
    python3 tools/check_fixtures.py ...  checks form and coverage

There is no strategy logic in this file. It never looks at a bar to find a stop, a
direction, an opening range or a share count. Every such decision was made by hand
from the specification text and is written below as a literal: side, stop, planned
risk, share count, which term set the size, entry bar, exit bar, exit reference, exit
type, flags, gap outcome. The helpers do two things only:
  - bars: turn "O H L C" strings into rows, and reflect a bar about 100 for the short
    mirrors (p -> 200 - p);
  - arithmetic on the literals: price after slippage, result per share, net, ret, R
    units, next equity, and the plain statistics of a stated list of returns.
Paper and -exec figures use decimal.Decimal. Notebook levels use IEEE doubles, in the
order SPEC 1.3 and IC-04 give (`nb_day`).
"""
import json
import os
import sys
from decimal import Decimal as D, getcontext

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tools"))
from fixture_format import run_entry                                                      # noqa: E402

getcontext().prec = 50
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "A")

# --------------------------------------------------------------------- spec IDs
PT = ["A1-paper.touch", "A2-paper.touch"]
PH = ["A1-paper.through", "A2-paper.through"]
P4 = ["A1-paper.touch", "A1-paper.through", "A2-paper.touch", "A2-paper.through"]
N25, N26 = ["A-nb2025"], ["A-nb2026"]
NB = N25 + N26
X1, X2 = ["A1-exec"], ["A2-exec"]
XX = X1 + X2
ALL_A = P4 + NB + XX
ALL_B = ["B0-paper", "B1-paper", "B2-paper", "B1-code-py", "B1-code-matlab",
         "B2-code-py", "B2-code-matlab", "B1-exec.text", "B1-exec.code",
         "B2-exec.text", "B2-exec.code"]
B_REASON = "Strategy A fixture. The Strategy B files have their own fixtures."

IDEAL = "idealised:zero_latency_next_print"
PROXY = "next_bar_open_proxy"
REST = "resting_order_level"
CLOSE = "scheduled_close"
COND = "conditional_bar_scenario"
SA = "scheduled_exit_approx"
DQ = "data_quality_unresolved"
UNOBS = "execution_unobservable"
VERIF = "no_trade_opening_verified"
REC = "recovered_second_source"
EQU = "equity_unknown"
FTS = "filled_through_stop"
NOPRINT = "entry_expired_no_print"

D1, D2, D3, D4, D5 = ("2099-01-05", "2099-01-06", "2099-01-07", "2099-01-08",
                      "2099-01-09")
DAYS = [D1, D2, D3, D4, D5]


# ------------------------------------------------------------------------ bars
def b(s, vol=1000):
    """'O H L C' -> one row."""
    return s.split() + [vol]


def m(s, vol=1000):
    """The same bar reflected about 100: p -> 200 - p, high and low exchanged."""
    o, h, l, c = [D(x) for x in s.split()]
    return ["%.2f" % (D(200) - x) for x in (o, l, h, c)] + [vol]


def seg(a, z, px):
    return [a, z, px, 1000]


TPL = {
    # No range, no direction.
    "flat": {"segments": [seg("09:30", "15:59", "100.00")]},
    # Standard long. O[09:30]=100.00, C[09:34]=100.50, low of the five bars 99.00,
    # high 100.60. Opens: 09:35 100.60, 09:36 100.70, 09:37 100.80. Last close 102.00.
    "long": {"segments": [seg("09:30", "09:34", "100.00"), seg("09:35", "15:59", "101.00")],
             "bars": {"09:30": b("100.00 100.20 99.00 99.90"),
                      "09:34": b("100.00 100.60 100.00 100.50"),
                      "09:35": b("100.60 100.70 100.50 100.70"),
                      "09:36": b("100.70 100.80 100.70 100.80"),
                      "09:37": b("100.80 101.00 100.80 101.00"),
                      "15:59": b("101.00 102.00 101.00 102.00")}},
    # Standard short: the same day reflected about 100. High of the five bars 101.00.
    "short": {"segments": [seg("09:30", "09:34", "100.00"), seg("09:35", "15:59", "99.00")],
              "bars": {"09:30": b("100.00 101.00 99.80 100.10"),
                       "09:34": b("100.00 100.00 99.40 99.50"),
                       "09:35": b("99.40 99.50 99.30 99.30"),
                       "09:36": b("99.30 99.30 99.20 99.20"),
                       "09:37": b("99.20 99.20 99.00 99.00"),
                       "15:59": b("99.00 99.00 98.00 98.00")}},
    # One-cent stop distance, long. O[09:30]=L1=100.09, C[09:34]=100.10.
    "tight_long": {"segments": [seg("09:30", "09:34", "100.11"),
                                seg("09:35", "09:59", "100.15"),
                                seg("10:00", "15:59", "100.40")],
                   "bars": {"09:30": b("100.09 100.12 100.09 100.11"),
                            "09:34": b("100.11 100.11 100.10 100.10"),
                            "09:35": b("100.10 100.15 100.10 100.12"),
                            "09:36": b("100.11 100.15 100.11 100.14"),
                            "09:37": b("100.12 100.15 100.12 100.15"),
                            "10:00": b("100.15 100.50 100.15 100.40"),
                            "15:59": b("100.40 100.45 100.40 100.45")}},
    # One-cent stop distance, short: the same day reflected about 100.
    "tight_short": {"segments": [seg("09:30", "09:34", "99.89"),
                                 seg("09:35", "09:59", "99.85"),
                                 seg("10:00", "15:59", "99.60")],
                    "bars": {"09:30": b("99.91 99.91 99.88 99.89"),
                             "09:34": b("99.89 99.90 99.89 99.90"),
                             "09:35": b("99.90 99.90 99.85 99.88"),
                             "09:36": b("99.89 99.89 99.85 99.86"),
                             "09:37": b("99.88 99.88 99.85 99.85"),
                             "10:00": b("99.85 99.85 99.50 99.60"),
                             "15:59": b("99.60 99.60 99.55 99.55")}},
}


def day(use, bars=None, segments=None, omit=None):
    o = {"use": use}
    if segments:
        o["segments"] = segments
    if bars:
        o["bars"] = bars
    if omit:
        o["omit"] = omit
    return o


def inp(days, gaps=None, halts=None, ssr=None, second=None, close=None):
    """`days`: list of day entries, from 2099-01-05 on."""
    dates = DAYS[:len(days)]
    close = close or {}
    used = {d["use"] for d in days if "use" in d}
    o = {"calendar": [[d, close.get(d, "16:00")] for d in dates],
         "templates": {k: TPL[k] for k in TPL if k in used},
         "days": dict(zip(dates, days))}
    if gaps:
        o["gaps"] = gaps
    if halts:
        o["halts"] = [{"date": d, "start": a, "end": z} for d, a, z in halts]
    if ssr:
        o["ssr"] = ssr
    if second:
        o["second"] = second
    return o


def second(date, bars, adjusted=False, proof=True):
    return {"adjusted": adjusted, "convention_proof": proof,
            "days": {date: {"bars": bars}}}


# ---------------------------------------------------------- arithmetic, exact files
ZERO = D(0)
COST = {"Gross": {"in": D("0"), "out": D("0"), "stop": D("0"), "c": D("0")},
        "Paper cost": {"in": D("0"), "out": D("0"), "stop": D("0"), "c": D("0.0005")},
        "S1": {"in": D("0.01"), "out": D("0.01"), "stop": D("0.01"), "c": D("0.0035")},
        "S2": {"in": D("0.02"), "out": D("0.02"), "stop": D("0.02"), "c": D("0.0035")}}
# Which cost term each kind of exit pays (SPEC 5.2). A limit fill at the target pays none.
PAYS = {"stop": "stop", "through_stop": "stop", "scheduled": "out", "target": None}
SIGN = {1: "+1", -1: "-1"}


def f2(x, n=4):
    s = "%.*f" % (n, x)
    return s.rstrip("0").rstrip(".") if "." in s else s


class Day:
    """Expected output of one session: its record, its trades, its derivation."""

    def __init__(self, date, sess, trades, why):
        self.date, self.sess, self.trades, self.why = date, sess, trades, why

    @property
    def net(self):
        return self.sess["net"]

    @property
    def ret(self):
        return self.sess["ret"]


def sess(date, status, eq, A, net, flags, ctx, d, stop, P, R, rule):
    known = A is not None
    return {"status": status, "equity_status": eq, "A": A,
            "net": net if status == "priced" else None,
            "ret": (ZERO if not known or net == 0 else net / A)
            if status == "priced" else None,
            "flags": sorted(set(flags)), "unpriced_context": sorted(set(ctx)),
            "direction": d, "stop": stop, "P_ref": P, "R_plan": R, "size_rule": rule}


def q(x):
    return None if x is None else D(str(x))


def trade(date, d, N, A, ebar, eref, eprice, ecls, stop, target, xbar, xref, xprice,
          xcls, xtype, ser, c, flags, defined=True, adv_ref=None, adv_price=None):
    """All figures of one completed trade from literals. `defined` is False when R_real is
    zero or negative (SPEC 1.5), which the caller states."""
    rps = d * (xprice - eprice) - 2 * c
    net = None if N is None or A is None else N * rps
    adv = None if adv_ref is None or net is None else N * (d * (adv_price - eprice) - 2 * c)
    rr = d * (eref - stop)
    why = "result per share = %s*(%s - %s) - 2*%s = %s" % (
        SIGN[d], f2(xprice), f2(eprice), f2(c), f2(rps))
    why += "; net = %d*%s = %s" % (N, f2(rps), f2(net)) if net is not None else \
        "; no share count, so no dollar result"
    if adv is not None:
        why += "; SX-adv: from %s, %s, net %s" % (f2(adv_ref), f2(adv_price), f2(adv))
    return {"date": date, "side": d, "shares": N, "entry_bar": ebar, "entry_ref": eref,
            "entry_price": eprice, "entry_class": ecls, "stop": stop, "target": target,
            "exit_bar": xbar, "exit_ref": xref, "exit_price": xprice, "exit_class": xcls,
            "exit_type": xtype, "stop_exit_ref": ser, "result_per_share": rps, "net": net,
            "R_real": rr, "R_budget": None if net is None else net / (D("0.01") * A),
            "R_stop": rps / rr if defined else None, "adv_exit_ref": adv_ref,
            "adv_exit_price": adv_price, "adv_net": adv, "flags": sorted(flags)}, why


def open_trade(date, d, N, ebar, eref, eprice, ecls, stop, target, flags):
    """A position still open where modelling stops (IC-37): entry stated, exit empty."""
    return {"date": date, "side": d, "shares": N, "entry_bar": ebar, "entry_ref": eref,
            "entry_price": eprice, "entry_class": ecls, "stop": stop, "target": target,
            "exit_bar": None, "exit_ref": None, "exit_price": None, "exit_class": None,
            "exit_type": None, "stop_exit_ref": None, "result_per_share": None, "net": None,
            "R_real": d * (eref - stop), "R_budget": None, "R_stop": None,
            "adv_exit_ref": None, "adv_exit_price": None, "adv_net": None,
            "flags": sorted(flags)}


def size_text(A, R, P, caps, N, rule):
    if A is None:
        return "A is unknown, so no N; at any A the smaller term is the %s term" % rule
    t = "/".join("%s" % f2(D(k) * A / P, 2) for k in caps)
    return "N: risk term 0.01*%s/%s = %s, cap term %s*%s/%s = %s; N = %s (%s)" % (
        f2(A), f2(R), f2(D("0.01") * A / R, 2), "/".join(caps), f2(A), f2(P), t, N, rule)


# ------------------------------------------------------------ days of the exact files
def paper_day(date, d, stop, P, R, N, target, xbar, xref, xtype, ser=None, A="25000",
              rule="risk", tflags=(), sflags=(), xcls=IDEAL):
    """A paper file's trade: entry O[09:35] = P, no slippage, 0.0005 a share a side."""
    A, stop, P, R, target, xref = q(A), q(stop), q(P), q(R), q(target), q(xref)
    t, why = trade(date, d, N, A, "09:35", P, P, IDEAL, stop, target, xbar, xref, xref,
                   xcls, xtype, ser, D("0.0005"), tflags)
    fl = list(tflags) + list(sflags) + ([EQU] if A is None else [])
    s = sess(date, "priced" if A is not None else "unpriced",
             "known" if A is not None else "unknown", A, t["net"], fl, [], d, stop, P, R,
             rule)
    return Day(date, s, [t], "%s: %s; %s" % (date, size_text(A, R, P, ["4"], N, rule), why))


LEVEL = {"E0": ("09:35", IDEAL), "E1": ("09:36", PROXY), "E2": ("09:37", PROXY)}


def exec_day(date, lvl, d, stop, Pref, R, N, eref, target, xbar, xref, xtype, ser=None,
             A="25000", rule="risk", cost="S1", tflags=(), sflags=(), xcls=None, adv=None,
             ebar=None, ecls=None, caps=("4.00", "1.33")):
    """An -exec trade. The reference prices, the exit bar and the exit type are literals."""
    k = COST[cost]
    A, stop, Pref, R, target, eref, xref, adv = [
        q(x) for x in (A, stop, Pref, R, target, eref, xref, adv)]
    pays = PAYS[xtype]
    slip = k[pays] if pays else ZERO
    through = xtype == "through_stop"
    t, why = trade(date, d, N, A, ebar or LEVEL[lvl][0], eref, eref + d * k["in"],
                   ecls or LEVEL[lvl][1], stop, target, xbar, xref, xref - d * slip,
                   xcls or {"stop": REST, "target": REST, "scheduled": CLOSE,
                            "through_stop": COND}[xtype],
                   xtype, ser, k["c"], tflags, defined=not through, adv_ref=adv,
                   adv_price=None if adv is None else adv - d * slip)
    fl = list(tflags) + list(sflags) + ([EQU] if A is None else [])
    s = sess(date, "priced" if A is not None else "unpriced",
             "known" if A is not None else "unknown", A, t["net"], fl, [], d, stop, Pref, R,
             rule)
    return Day(date, s, [t], "%s, %s: %s; %s" % (
        date, lvl, size_text(A, R, Pref, list(caps), N, rule), why))


def zero_day(date, flags=(), d=None, stop=None, P=None, R=None, rule=None, A="25000",
             why="", unknown=False):
    """No position; a zero return, recorded."""
    A = None if unknown else q(A)
    s = sess(date, "priced", "unknown" if unknown else "known", A, ZERO, flags, [], d,
             q(stop), q(P), q(R), rule)
    return Day(date, s, [], "%s: %s" % (date, why))


def lost_day(date, flags, ctx, d=None, stop=None, P=None, R=None, rule=None, A="25000",
             t=None, why=""):
    """No recorded return for a reason of the session's own."""
    A = q(A)
    fl = list(flags) + (t["flags"] if t else []) + ([EQU] if A is None else [])
    s = sess(date, "unpriced", "known" if A is not None else "unknown", A, None, fl, ctx, d,
             q(stop), q(P), q(R), rule)
    return Day(date, s, [t] if t else [], "%s: %s" % (date, why))


# M-maint-ref caps by side: QQQ, TQQQ (SPEC 3, IC-32).
CAPS = {1: ("4.00", "1.33"), -1: ("3.33", "1.11")}
# The two standard days. Reference prices by level, with the target each one gives.
STD = {
    ("P", 1): ("100.60", "116.60"), ("P", -1): ("99.40", "83.40"),
    ("E0", 1): ("100.60", "116.60"), ("E0", -1): ("99.40", "83.40"),
    ("E1", 1): ("100.70", "117.70"), ("E1", -1): ("99.30", "82.30"),
    ("E2", 1): ("100.80", "118.80"), ("E2", -1): ("99.20", "81.20")}
SIDE = {1: {"stop": "99.00", "Pref": "100.50", "close": "102.00"},
        -1: {"stop": "101.00", "Pref": "99.50", "close": "98.00"}}


def std_paper(date=D2, d=1, N=156, A="25000", xbar="15:59", xref=None, xtype="scheduled",
              ser=None, tflags=(), sflags=(), xcls=IDEAL):
    """Standard day, paper file: entry 09:35 at 100.60 (99.40), risk 1.60."""
    p, tgt = STD["P", d]
    return paper_day(date, d, SIDE[d]["stop"], p, "1.60", N, tgt, xbar,
                     xref or SIDE[d]["close"], xtype, ser, A, "risk", tflags, sflags, xcls)


def std_exec(lvl="E1", date=D2, d=1, N=166, A="25000", cost="S1", xbar="15:59", xref=None,
             xtype="scheduled", ser=None, tflags=None, sflags=(), **kw):
    """Standard day, -exec file: P_ref = C[09:34] = 100.50 (99.50), planned risk 1.50."""
    p, tgt = STD[lvl, d]
    if tflags is None:
        tflags = (SA,)
    return exec_day(date, lvl, d, SIDE[d]["stop"], SIDE[d]["Pref"], "1.50", N, p, tgt, xbar,
                    xref or SIDE[d]["close"], xtype, ser, A, "risk", cost, tflags, sflags,
                    caps=kw.pop("caps", CAPS[d]), **kw)


def std_open(lvl, date=D2, d=1, N=166, flags=(), eref=None, target=None, cost="S1"):
    """The standard entry, still open where modelling stops."""
    p, tgt = STD[lvl, d]
    p, tgt = q(eref or p), q(target or tgt)
    return open_trade(date, d, N, LEVEL[lvl][0] if lvl != "P" else "09:35", p,
                      p + d * (COST[cost]["in"] if lvl != "P" else ZERO),
                      LEVEL[lvl][1] if lvl != "P" else IDEAL, q(SIDE[d]["stop"]), tgt, flags)


# ------------------------------------------------------------- notebook files, doubles
OMIT = "omit"


def nb_day(date, d, entry, ext, N, mult, xbar, x, xtype="scheduled", ser=None, ebar="09:35",
           A=25000.0, flags=()):
    """A notebook trade in IEEE doubles. ext: the first five rows' low (long) or high
    (short), a literal. x: the exit price, or 'S' / 'T' for the rebuilt level."""
    ratio = abs(ext / entry - 1)                                   # SPEC 1.3
    stop = entry * (1 - ratio) if d == 1 else entry * (1 + ratio)
    target = None if mult is None else (
        entry * (1 + mult * ratio) if d == 1 else entry * (1 - mult * ratio))
    px = {"S": stop, "T": target}[x] if isinstance(x, str) else x
    net = N * (d * (px - entry)) - N * 0.0005 * 2                  # IC-05
    t = {"date": date, "side": d, "shares": N, "entry_bar": ebar, "entry_ref": entry,
         "entry_price": entry, "entry_class": IDEAL, "stop": stop, "target": target,
         "exit_bar": xbar, "exit_ref": px, "exit_price": px, "exit_class": IDEAL,
         "exit_type": xtype, "stop_exit_ref": ser,
         "result_per_share": d * (px - entry) - 0.0005 * 2, "net": net,
         "R_real": None, "R_budget": None, "R_stop": None,
         "flags": sorted(f for f in flags if f != REC)}
    if ser == OMIT:
        del t["stop_exit_ref"]
    s = {"row": "processed", "A": A, "net": net, "ret": net / A, "aum": A + net,
         "flags": sorted(flags), "direction": d, "stop_ratio": ratio}
    why = ("%s: ratio = abs(%r/%r - 1) = %r; stop level %r%s; shares = floor(min(%r*0.01/(%r"
           "*ratio) = %.4f, 4*%r/%r = %.4f)) = %d; net = %d*(%r) - %d*0.0005*2 = %.6f") % (
        date, ext, entry, ratio, stop, "" if target is None else ", target %r" % target,
        A, entry, A * 0.01 / (entry * ratio), A, entry, 4 * A / entry, N, N,
        d * (px - entry), N, net)
    return Day(date, s, [t], why)


def nb_flat(date, d, why, A=25000.0, ratio=OMIT):
    s = {"row": "processed", "A": A, "net": 0.0, "ret": 0.0, "aum": A, "flags": []}
    if d is not None:
        s["direction"] = d
    if ratio != OMIT:
        s["stop_ratio"] = ratio
    return Day(date, s, [], "%s: %s" % (date, why))


def nb_std(mult, date=D2, d=1, N=156, **kw):
    a = {"entry": 100.60 if d == 1 else 99.40, "ext": 99.00 if d == 1 else 101.00,
         "xbar": "15:59", "x": 102.00 if d == 1 else 98.00}
    a.update(kw)
    return nb_day(date, d, N=N, mult=mult, **a)


# ---------------------------------------------------------------------- orders
# Default delays: feed 1, wait 0, proc 1, tx 1. E0 counts all four as zero.
DELAYS = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
TS = {"E0": ("09:35:00", "09:35:00", "09:35:00", "09:35:00", "09:35:00", "09:35:00"),
      "E1": ("09:35:00", "09:35:01", "09:35:01", "09:35:02", "09:35:03", "09:36:00"),
      "E2": ("09:36:00", "09:36:01", "09:36:01", "09:36:02", "09:36:03", "09:37:00")}
EXPIRY = {"E0": "09:36:00", "E1": "09:37:00", "E2": "09:38:00"}
TSK = ("decision_bar_end_ts", "data_available_ts", "decision_ts", "order_submit_ts",
       "order_live_ts", "fill_ref_bar_start_ts")


def o_open(lvl="E1", date=D2, d=1, N=166, ref=None, outcome="filled", gap=None,
           life="F-AX3", expiry=None, fill_ts=None, ts=None, cls=None):
    """An opening order. ref None means not filled."""
    o = {"date": date, "kind": "open", "side": d, "shares": N}
    o.update(zip(TSK, ts or TS[lvl]))
    o.update({"lifetime_rule": life, "entry_expiry_ts": expiry or EXPIRY[lvl],
              "outcome": outcome, "gap_class": gap,
              "fill_ts": None if ref is None else (fill_ts or TS[lvl][5]),
              "ref_price": q(ref),
              "fill_class": None if ref is None else (cls or LEVEL[lvl][1])})
    return o


def o_close(live, start, ref, fill_ts, date=D2, d=1, N=166, outcome="filled", gap=None):
    """The closing order after a fill at or beyond the stop."""
    return {"date": date, "kind": "close", "side": d, "shares": N,
            "decision_bar_end_ts": None, "data_available_ts": None, "decision_ts": None,
            "order_submit_ts": None, "order_live_ts": live, "fill_ref_bar_start_ts": start,
            "lifetime_rule": None, "entry_expiry_ts": None, "outcome": outcome,
            "gap_class": gap, "fill_ts": fill_ts, "ref_price": q(ref),
            "fill_class": None if ref is None else COND}


def X(lvl="E1", delays=None, cost="S1", margin="M-maint-ref", over=None, test=None):
    r = {"entry_level": lvl, "delays": delays or DELAYS, "lambda_stop": "1",
         "cost": {"scenario": cost}, "margin": margin and {"scenario": margin}}
    if over:
        r["overrides"] = over
    if test:
        r["test"] = test
    return r


def delays(feed, wait, proc="1", tx="1"):
    return {"feed": feed, "wait": wait, "proc": proc, "tx": tx}


# ------------------------------------------------------------------------ cell
def figs(rets, dd=None, fre=False):
    """VAL 8.1 on a stated list of returns. dd: the drawdown, stated only when it is zero."""
    n = len(rets)
    total = D(1)
    for r in rets:
        total *= 1 + r
    total = sum(rets) if fre else total - 1
    mean = sum(rets) / n
    var = sum((r - mean) ** 2 for r in rets) / (n - 1) if n > 1 else None
    vol = None if not var else var.sqrt() * D(252).sqrt()
    out = {"total_return": total, "mean_ret": mean, "ann_vol": vol,
           "sharpe": None if vol is None else mean / var.sqrt() * D(252).sqrt()}
    if dd is not None:
        out["max_drawdown"] = D(dd)
    return out


def cell(cls, n, priced, own=(), eqonly=(), eqfrom=None, rec=(), headline=None, desc=None,
         low=None, high=None, partial=False):
    o = {"class": cls, "n_sessions": n, "n_priced": priced, "n_unpriced": n - priced,
         "n_warmup": 0, "unpriced_own": list(own), "unpriced_equity_only": list(eqonly),
         "equity_unknown_from": eqfrom, "recovered": list(rec), "headline": headline}
    if not partial:
        o.update({"descriptive": desc, "or_low": low, "or_high": high})
    return o


# -------------------------------------------------------------------- the files
FIXTURES = []


class Fx:
    def __init__(self, fid, title):
        self.o = {"fixture": fid, "title": title,
                  "label": "prototype, provisional configuration; synthetic", "cases": [],
                  "not_applicable": [{"specs": ALL_B, "reason": B_REASON}], "withheld": [],
                  "spec_questions": []}
        FIXTURES.append(self)

    def case(self, name, note, data):
        c = {"case": name, "note": note, "input": data, "runs": []}
        self.o["cases"].append(c)
        return Case(c)

    def na(self, specs, reason):
        self.o["not_applicable"].append({"specs": specs, "reason": reason})

    def ask(self, text):
        self.o["spec_questions"].append(text)

    def withhold(self, text):
        self.o["withheld"].append(text)


class Case:
    def __init__(self, c):
        self.c = c

    def run(self, specs, run, days, why, orders=None, cell=None):
        e = {"status": "completed", "sessions": {x.date: x.sess for x in days},
             "trades": [t for x in days for t in x.trades]}
        if orders is not None:
            e["orders"] = orders
        if cell is not None:
            e["cell"] = cell
        self.c["runs"].append(run_entry(specs, run, e, " | ".join(
            [why] + [x.why for x in days])))

    def refused(self, specs, run, reason, why):
        self.c["runs"].append({"specs": specs, "run": run, "why": why,
                               "expect": {"status": "refused", "refusal": reason}})

    def nb(self, why, **kw):
        """The same notebook day for both files; only the target differs."""
        self.run(N25, {}, [nb_std(None, **kw)], why + " No target is set in the 2025 file.")
        self.run(N26, {}, [nb_std(10, **kw)], why)


def js(x):
    if isinstance(x, D):
        return int(x) if x == x.to_integral_value() else float(x)
    if isinstance(x, dict):
        return {k: js(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [js(v) for v in x]
    return x


F = day("flat")
L = day("long")
S = day("short")
PRIOR = "Session 1 is a flat day without a trade, so that the notebook files have a first row to skip."
NB_EX = ("Notebook files: no order timing, no fill class beyond the idealised one and no "
         "closing-order rule (SPEC 1.3). ")

# =========================================================================== A-1
x = Fx("A-1", "Up, down and flat first candle")
c = x.case("up", "Close of 09:34 above the open of 09:30. The 09:30 bar alone closes down, so a "
           "single-bar reading gives the wrong side. " + PRIOR, inp([F, L]))
c.run(P4, {}, [zero_day(D1, d=0, why="C[09:34] = O[09:30] = 100.00, d = 0, no trade"),
               std_paper()],
      "d = sign(100.50 - 100.00) = +1; stop = L1 = 99.00; entry O[09:35] = 100.60; $R = 1.60; "
      "T = 116.60 is not reached; exit at C[15:59] = 102.00.")
c.nb("Rows 1 to 5 are 09:30-09:34; entry at the open of row 6.")
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [std_exec(lv)],
          "d = +1; P_ref = C[09:34] = 100.50; R_plan = 1.50; entry reference is the open of the "
          "level's fill bar; T = P_fill + 10*R_real is not reached; scheduled exit at 102.00.",
          orders=[o_open(lv, ref=STD[lv, 1][0])])
c.run(XX, X(cost="Gross"), [std_exec(cost="Gross")], "The E1 trade without any cost.")
c.run(XX, X(cost="Paper cost"), [std_exec(cost="Paper cost")],
      "The E1 trade with 0.0005 a share a side and no slippage.")
c.run(XX, X(cost="S2", margin="M-1x"), [std_exec(cost="S2", caps=("1.00",))],
      "The E1 trade with 2 cents in and out. At M-1x the cap term is 25000/100.50 = 248.76, "
      "still above the risk term 166.67, so N is unchanged.")
c = x.case("down", "The same day reflected about 100. " + PRIOR, inp([F, S]))
c.run(P4, {}, [std_paper(d=-1)],
      "d = sign(99.50 - 100.00) = -1; stop = H1 = 101.00; entry 99.40; $R = 1.60; T = 83.40.")
c.nb("Mirror of the long day; stop from the highest high of rows 1 to 5.", d=-1)
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [std_exec(lv, d=-1)], "d = -1; P_ref = 99.50; stop 101.00; R_plan = 1.50.",
          orders=[o_open(lv, d=-1, ref=STD[lv, -1][0])])
c.run(XX, X(cost="S2"), [std_exec(d=-1, cost="S2")], "The E1 short with 2 cents in and out.")
c = x.case("flat", "Every opening bar at 100.00; the price then moves to 105.00, so any order "
           "would show.", inp([F, day("flat", segments=[seg("09:35", "15:59", "105.00")])]))
c.run(P4, {}, [zero_day(D2, d=0, why="d = 0, no trade, no flag")], "C[09:34] = O[09:30].")
c.run(NB, {}, [nb_flat(D2, 0, "close of row 5 equals open of row 1: no trade")],
      "The equity of the previous row is copied forward.")
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [zero_day(D2, d=0, why="d = 0, no order, no flag")],
          "C[09:34] = O[09:30].", orders=[])
c = x.case("first session of the file", "Two standard long days, no flat day before them. Paper "
           "and -exec files trade the first session; the notebooks skip it. The second session "
           "is sized from the equity after the first.", inp([L, L]))
p1 = std_paper(D1)
p2 = std_paper(D2, N=157, A=D(25000) + p1.net)
c.run(P4, {}, [p1, p2], "A after session 1 = 25000 + 218.244 = 25218.244.")
e1 = std_exec(date=D1)
e2 = std_exec(date=D2, N=168, A=D(25000) + e1.net)
c.run(XX, X(), [e1, e2], "A after session 1 = 25000 + 211.318 = 25211.318.")
n1 = Day(D1, {"row": "first", "aum": 25000.0}, [], D1 + ": first row of the file, not traded")
c.run(N25, {}, [n1, nb_std(None)], "The loop starts at the second day; its equity is 25000.")
c.run(N26, {}, [n1, nb_std(10)], "The loop starts at the second day; its equity is 25000.")
x.ask("Notebook files, entry and direction. SPEC 1.3 (R-1.3) never states the entry price or the "
      "direction test; IC-05 only says that the exit scan starts at the sixth row. Read here: "
      "direction = sign(close of row 5 - open of row 1), entry = open of row 6.")
x.ask("Notebook files, first row and rows without a trade. INTERFACE 3.1 does not say what `A`, "
      "`net` and `ret` hold in the row `first`, or what `stop_ratio` holds when the direction is "
      "0. Those fields are left out of the expectation; `aum` = 25000 in the first row is stated "
      "(SPEC 0.3).")
x.ask("Named flags. The Reading of the -exec files says `f` is 'flagged as unset', and SPEC 2.3 "
      "says locate availability is 'flagged as unverified'. Neither passage nor INTERFACE names an "
      "output flag. Read here: no entry in `flags`.")
x.ask("`fill_ts` and the fill time used for `order_live_ts` of a closing order. SPEC 2.1 step 7 "
      "calls fill_ts the time of the first eligible print, which bars do not show. Read "
      "throughout: the start of the bar whose open is the reference price.")

# =========================================================================== A-2
x = Fx("A-2", "Open equals close, high differs from low")
c = x.case("doji", "O[09:30] = C[09:34] = 100.00 with a range of 98.50 to 101.50. Bar 09:30 alone "
           "closes up and bar 09:34 alone closes up. The price then rises to 105.00.",
           inp([F, day("flat", segments=[seg("09:35", "15:59", "105.00")],
                       bars={"09:30": b("100.00 101.50 99.00 100.40"),
                             "09:34": b("99.80 100.20 98.50 100.00")})]))
c.run(P4, {}, [zero_day(D2, d=0, why="d = sign(100.00 - 100.00) = 0, no trade, no flag")],
      "The test is the close of 09:34 against the open of 09:30, whatever the range.")
c.run(NB, {}, [nb_flat(D2, 0, "close of row 5 equals open of row 1: no trade")], "As coded.")
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [zero_day(D2, d=0, why="d = 0, no order, no flag")], "IC-12 test 2.",
          orders=[])

# =========================================================================== A-3
A3a = {"09:35": "99.00 99.60 98.90 99.50", "09:36": "99.60 99.90 99.50 99.80",
       "09:37": "99.80 100.00 99.70 100.00"}
A3b = {"09:35": "98.70 98.90 98.50 98.80", "09:36": "98.55 98.90 98.50 98.80",
       "09:37": "98.80 99.20 98.70 99.10", "11:00": "100.00 100.10 98.20 99.00"}
bars = lambda t, fn=b: {k: fn(v) for k, v in t.items()}


def a3(x, d, tag):
    """A-3 and its mirror. Every price of the mirror is 200 minus the long one."""
    use, fn, stop = ("long", b, "99.00") if d == 1 else ("short", m, "101.00")
    pr = "100.50" if d == 1 else "99.50"
    M = (lambda s: s) if d == 1 else (lambda s: "%.2f" % (D(200) - D(s)))
    c = x.case(tag + "at the stop", "O[09:35] is exactly the stop, %s. " % stop + PRIOR,
               inp([F, day(use, bars(A3a, fn))]))
    c.run(P4, {}, [zero_day(D2, ["no_order_zero_risk"], d, stop, stop, "0",
                            why="$R = |P - S| = 0: no trade, logged (F-A3, IC-13)")],
          "The entry price O[09:35] equals the stop.")
    c.run(NB, {}, [nb_flat(D2, d, "ratio = abs(%s/%s - 1) = 0.0: shares 0, the day is flat"
                           % (stop, stop), ratio=0.0)], "SPEC 1.3, zero distance.")
    c.run(XX, X("E0"), [exec_day(D2, "E0", d, stop, pr, "1.50", 166, M("99.00"), None, "09:36",
                                 M("99.60"), "through_stop", "next_bar_open_scenario",
                                 tflags=[FTS], adv=M("98.90"),
                                 caps=CAPS[d])],
          "The fill at O[09:35] stands. R_real = 0, so the position is closed at O[09:36] less "
          "s_stop, never at O[09:35]. SX-adv takes the worse of the 09:35 extreme %s and "
          "O[09:36] = %s." % (M("98.90"), M("99.60")),
          orders=[o_open("E0", d=d, ref=M("99.00")),
                  o_close("09:35:01", "09:36:00", M("99.60"), "09:36:00", d=d)])
    c.run(XX, X("E1"), [exec_day(D2, "E1", d, stop, pr, "1.50", 166, M("99.60"), M("105.60"),
                                 "15:59", M("102.00"), "scheduled", tflags=[SA],
                                 caps=CAPS[d])],
          "E1 does not read bar 09:35. O[09:36] lies inside the stop: R_real = 0.60, T = %s, "
          "ordinary trade." % M("105.60"), orders=[o_open("E1", d=d, ref=M("99.60"))])
    c = x.case(tag + "beyond the stop", "O[09:35] = %s, 0.30 beyond the stop %s. " % (
        M("98.70"), stop) + PRIOR, inp([F, day(use, bars(A3b, fn))]))
    c.run(P4, {}, [zero_day(D2, ["no_order_zero_risk"], d, stop, M("98.70"), "-0.30",
                            why="$R = d*(P - S) = -0.30: no trade, logged")],
          "F-A3, IC-13.")
    e, xx, s = (98.70, 99.00, "%.2f" % 98.40) if d == 1 else (101.30, 101.00, "101.60")
    for sp, mu in ((N25, None), (N26, 10)):
        c.run(sp, {}, [nb_day(D2, d, e, xx, 833, mu, "11:00", "S", "stop", "resting_level")],
              "The coded stop lands on the other side of the entry, at about %s. It is first "
              "touched at 11:00 (extreme %s), which opens inside it." % (s, M("98.20")))
    c.run(XX, X("E0"), [exec_day(D2, "E0", d, stop, pr, "1.50", 166, M("98.70"), None, "09:36",
                                 M("98.55"), "through_stop", "next_bar_open_scenario",
                                 tflags=[FTS], adv=M("98.50"),
                                 caps=CAPS[d])],
          "R_real = -0.30. The fill stands and is closed at O[09:36] less s_stop. SX-adv from the "
          "09:35 extreme %s." % M("98.50"),
          orders=[o_open("E0", d=d, ref=M("98.70")),
                  o_close("09:35:01", "09:36:00", M("98.55"), "09:36:00", d=d)])


x = Fx("A-3", "09:35 open at or beyond the stop (long; the short mirror is in A-18)")
a3(x, 1, "")

# =========================================================================== A-4
TIGHT = {1: {"S": "100.09", "P": "100.10", "NP": 999, "TP": "100.20", "e": "100.11",
             "TX": "100.31", "X1": ("4.00", 999), "X2": ("1.33", 332), "M1": 249},
         -1: {"S": "99.91", "P": "99.90", "NP": 1001, "TP": "99.80", "e": "99.89",
              "TX": "99.69", "X1": ("3.33", 833), "X2": ("1.11", 277), "M1": 250}}


def tight_paper(date, d, N="std", A="25000", **kw):
    t = TIGHT[d]
    return paper_day(date, d, t["S"], t["P"], "0.01", t["NP"] if N == "std" else N, t["TP"],
                     "10:00", t["TP"], "target", None, A, "cap", ["cap_bound"], **kw)


def tight_exec(date, d, N, cap, A="25000", **kw):
    t = TIGHT[d]
    return exec_day(date, "E1", d, t["S"], t["P"], "0.01", N, t["e"], t["TX"], "10:00",
                    t["TX"], "target", None, A, "cap", "S1", ["cap_bound"], caps=(cap,), **kw)


def a4_runs(c, d):
    t = TIGHT[d]
    use = "long" if d == 1 else "short"
    c.run(P4, {}, [tight_paper(D2, d)],
          "$R = 0.01; the cap term is far below the risk term 25000, so the cap sets the size. "
          "No minimum distance. T = P + 10*d*0.01 = %s, traded through at 10:00." % t["TP"])
    en, ex = (100.10, 100.09) if d == 1 else (99.90, 99.91)
    c.run(N25, {}, [nb_day(D2, d, en, ex, t["NP"], None, "15:59", 100.45 if d == 1 else 99.55)],
          "The cap term sets the size. No target, so the scheduled exit.")
    c.run(N26, {}, [nb_day(D2, d, en, ex, t["NP"], 10, "10:00", "T", "target")],
          "The cap term sets the size. The rebuilt target is reached at 10:00.")
    for sp, k in ((X1, "X1"), (X2, "X2")):
        cap, n = t[k]
        c.run(sp, X(), [tight_exec(D2, d, n, cap)],
              "R_plan = 0.01 and P_ref = %s: the %s cap %s sets the size. R_real = 0.02, "
              "T = %s, traded through by more than a tick at 10:00; the limit pays no slippage."
              % (t["P"], use, cap, t["TX"]), orders=[o_open(d=d, N=n, ref=t["e"])])
    c.run(XX, X(margin="M-1x"), [tight_exec(D2, d, t["M1"], "1.00")],
          "M-1x: the cap term is 25000/%s." % t["P"])


x = Fx("A-4", "One-cent stop distance (long; the short mirror is in A-18 and A-19)")
c = x.case("one cent", "Opening low 100.09, C[09:34] = O[09:35] = 100.10. " + PRIOR,
           inp([F, day("tight_long")]))
a4_runs(c, 1)

# =========================================================================== A-5
STOPBAR = {"10:30": "100.90 101.00 98.80 99.20"}
GAPBAR = {"10:30": "98.60 98.90 98.40 98.70"}


def a5(x, d, tag):
    use, fn, S_ = ("long", b, "99.00") if d == 1 else ("short", m, "101.00")
    c = x.case(tag + "stop inside a bar", "Bar 10:30 opens inside the stop %s and trades 0.20 "
               "beyond it. The price is back to its old level one minute later. " % S_ + PRIOR,
               inp([F, day(use, bars(STOPBAR, fn))]))
    k = dict(d=d, xbar="10:30", xref=S_, xtype="stop", ser="resting_level")
    c.run(P4, {}, [std_paper(**k)], "First touch at 10:30, which opens inside: exit at the stop.")
    c.nb("First touch at 10:30: exit at the rebuilt stop level.", d=d, xbar="10:30", x="S",
         xtype="stop", ser="resting_level")
    for lv in ("E0", "E1"):
        c.run(XX, X(lv), [std_exec(lv, tflags=(), **k)],
              "Exit at worse(S, O_b) = S, less s_stop.")
    for co in ("Gross", "Paper cost", "S2"):
        c.run(XX, X(cost=co), [std_exec(cost=co, tflags=(), **k)],
              "The same exit under %s; s_stop = %s." % (co, f2(COST[co]["stop"])))


x = Fx("A-5", "Stop reached inside a bar (long; the short mirror is in A-18)")
a5(x, 1, "")


# =========================================================================== A-6
def a6(x, d, tag):
    use, fn, px = ("long", b, "98.60") if d == 1 else ("short", m, "101.40")
    c = x.case(tag + "gap through the stop", "Bar 10:30 opens at %s, 0.40 beyond the stop. " % px
               + PRIOR, inp([F, day(use, bars(GAPBAR, fn))]))
    k = dict(d=d, xbar="10:30", xref=px, xtype="stop", ser="gap_open")
    c.run(P4, {}, [std_paper(**k)], "The bar opens beyond the stop: exit at its open.")
    c.nb("The bar opens beyond the stop: exit at its open.", d=d, xbar="10:30", x=float(px),
         xtype="stop", ser="gap_open")
    for lv in ("E0", "E1"):
        c.run(XX, X(lv), [std_exec(lv, tflags=(), **k)],
              "Exit at worse(S, O_b) = O_b, less s_stop.")


x = Fx("A-6", "Bar opens beyond the stop (long; the short mirror is in A-18)")
a6(x, 1, "")


# =========================================================================== A-7
def a7(x, d, tag):
    use, fn, S_ = ("long", b, "99.00") if d == 1 else ("short", m, "101.00")
    c = x.case(tag + "stop and target in one bar", "Bar 10:30 opens inside both levels and trades "
               "beyond both. " + PRIOR,
               inp([F, day(use, bars({"10:30": "101.00 130.00 98.50 110.00"}, fn))]))
    k = dict(d=d, xbar="10:30", xref=S_, xtype="stop", ser="resting_level",
             tflags=["ambiguous_bar"])
    c.run(P4, {}, [std_paper(**k)], "Both tests hold in bar 10:30: stop first, flagged.")
    n = dict(d=d, xbar="10:30", x="S", xtype="stop", ser="resting_level")
    c.run(N25, {}, [nb_std(None, **n)], "No target is set, so only the stop is reached: no flag.")
    c.run(N25, {"test": {"target_R": "10"}}, [nb_std(10, flags=["ambiguous_bar"], **n)],
          "With the target set by the fixture (IC-06): tie to the stop, flagged.")
    c.run(N26, {}, [nb_std(10, flags=["ambiguous_bar"], **n)], "Tie to the stop, flagged.")
    for lv in ("E0", "E1"):
        c.run(XX, X(lv), [std_exec(lv, **k)], "Both reached in bar 10:30: stop first, flagged.")


x = Fx("A-7", "Stop and target in one bar (long; the short mirror is in A-18)")
a7(x, 1, "")

# =========================================================================== A-8
A8 = {"09:30": "99.50 99.80 99.00 99.60", "09:34": "99.60 99.95 99.60 99.90",
      "09:35": "100.00 100.10 99.90 100.00", "09:36": "100.00 100.30 99.90 100.20",
      "09:37": "100.00 100.30 100.00 100.20", "15:59": "105.00 106.00 105.00 106.00"}


def a8_day(d, extreme):
    fn, use = (b, "long") if d == 1 else (m, "short")
    t = bars(A8, fn)
    t["10:30"] = (["105.00", extreme, "104.90", "105.00", 1000] if d == 1 else
                  ["95.00", "95.10", extreme, "95.00", 1000])
    lo, hi = ("99.60", "105.00") if d == 1 else ("100.40", "95.00")
    return day(use, t, segments=[seg("09:30", "09:34", lo), seg("09:35", "15:59", hi)])


def a8(x, d, tag):
    s, P, T, Pr, C, word = (("99.00", "100.00", "110.00", "99.90", "106.00", "high") if d == 1 else
                            ("101.00", "100.00", "90.00", "100.10", "94.00", "low"))
    ext = 99.00 if d == 1 else 101.00
    kp = (D2, d, s, P, "1.00", 250, T)
    p_t = lambda: paper_day(*kp, "10:30", T, "target")
    p_s = lambda: paper_day(*kp, "15:59", C, "scheduled")
    n_s = lambda mu: nb_day(D2, d, 100.0, ext, 249, mu, "15:59", float(C))
    n_t = lambda mu: nb_day(D2, d, 100.0, ext, 249, mu, "10:30", "T", "target")
    set10 = {"test": {"target_R": "10"}}
    # A2-exec, short: 1.11*25000/100.10 = 277.22 is just below the risk term 277.78.
    sizes = ([(XX, ("4.00", "1.33"), "risk", ())] if d == 1 else
             [(X1, ("3.33",), "risk", ()), (X2, ("1.11",), "cap", ("cap_bound",))])

    def xs(c, hit, why):
        for sp, cap, rule, fl in sizes:
            for lv in ("E0", "E1", "E2"):
                a = ("10:30", T, "target") if hit else ("15:59", C, "scheduled")
                c.run(sp, X(lv), [exec_day(D2, lv, d, s, Pr, "0.90", 277, P, T, *a, rule=rule,
                                           tflags=list(fl) + ([] if hit else [SA]), caps=cap)],
                      why)
    c = x.case(tag + "extreme equals the decimal target", "Entry reference 100.00 at every level, "
               "stop %s, decimal target %s. The %s of bar 10:30 is exactly %s. " % (
                   s, T, word, T) + PRIOR, inp([F, a8_day(d, T)]))
    c.run(PT, {}, [p_t()], "Touch: the %s equals T exactly (IC-01), so it fills at T." % word)
    c.run(PH, {}, [p_s()], "Through: equality is not enough; scheduled exit at %s." % C)
    c.run(N25, {}, [n_s(None)], "No target is set.")
    if d == 1:
        c.run(N25, set10, [n_s(10)], "Strict test: 110.00 is not above 110.00000000000001.")
        c.run(N26, {}, [n_s(10)],
              "Touch test against the coded level 110.00000000000001: 110.00 falls short, no fill.")
    xs(c, False, "The limit needs a trade through T by one tick; equality does not fill.")
    if d == 1:
        c = x.case("high equals the coded target", "The high of bar 10:30 is the double that the "
                   "notebook expression gives, 110.00000000000001. " + PRIOR,
                   inp([F, a8_day(1, "110.00000000000001")]))
        c.run(PT, {}, [p_t()], "Touch: the high is at or above 110.")
        c.run(PH, {}, [p_t()], "Through: compared exactly (IC-01), the high is above 110.")
        c.run(N26, {}, [n_t(10)], "The high equals the coded level, so the touch test fills.")
        c.run(N25, {}, [n_s(None)], "No target is set.")
        c.run(N25, set10, [n_s(10)], "The high equals the coded level; the test is strict: no fill.")
        xs(c, False, "The high is less than one tick above T: no fill.")
    c = x.case(tag + "one tick through the target", "The %s of bar 10:30 is one cent beyond %s. "
               % (word, T) + PRIOR, inp([F, a8_day(d, "110.01" if d == 1 else "89.99")]))
    c.run(P4, {}, [p_t()], "Both paper variants fill at T; the bar opened short of it.")
    c.run(N25, {}, [n_s(None)], "No target is set.")
    c.run(N25, set10, [n_t(10)], "Strictly through the coded level: fills at that level.")
    c.run(N26, {}, [n_t(10)], "Beyond the coded level: fills at that level.")
    xs(c, True, "Traded through T by exactly one tick: the limit fills at T, no slippage.")


x = Fx("A-8", "High exactly equals the target (long; the short mirror is in A-18)")
a8(x, 1, "")


# =========================================================================== A-9
def a9(x, d, tag):
    use, fn, px = ("long", b, "125.00") if d == 1 else ("short", m, "75.00")
    c = x.case(tag + "gap through the target", "Bar 10:30 opens at %s, beyond every target. " % px
               + PRIOR, inp([F, day(use, bars({"10:30": "125.00 126.00 124.00 125.00"}, fn))]))
    c.run(P4, {}, [std_paper(d=d, xbar="10:30", xref=px, xtype="target")],
          "The bar opens beyond T: exit at its open (F-A7).")
    c.run(N25, {}, [nb_std(None, d=d)], "No target is set: scheduled exit.")
    n = dict(d=d, xbar="10:30", x=float(px), xtype="target")
    c.run(N25, {"test": {"target_R": "10"}}, [nb_std(10, **n)], "Exit at the bar's open.")
    c.run(N26, {}, [nb_std(10, **n)], "Exit at the bar's open.")
    for lv in ("E0", "E1"):
        c.run(XX, X(lv), [std_exec(lv, d=d, xbar="10:30", xref=STD[lv, d][1], xtype="target",
                                   tflags=())],
              "A bar that opens beyond T still fills the limit at T (SPEC 2.3).")


x = Fx("A-9", "Bar opens beyond the target (long; the short mirror is in A-18)")
a9(x, 1, "")

# ========================================================================== A-10
x = Fx("A-10", "Early close, with vendor bars after 13:00")
c = x.case("early close", "Calendar close 13:00. The vendor delivers bars to 15:59. C[12:59] = "
           "101.50, C[15:59] = 104.50. " + PRIOR,
           inp([F, day("long", segments=[seg("13:00", "15:59", "104.00")],
                       bars={"12:59": b("101.00 101.50 101.00 101.50"),
                             "15:59": b("104.00 104.50 104.00 104.50")})], close={D2: "13:00"}))
c.run(P4, {}, [std_paper(xbar="12:59", xref="101.50")],
      "The last regular bar is 12:59; later bars are excluded before anything is computed.")
c.run(N25, {}, [nb_std(None, x=104.50)], "Keeps 09:30-15:59 on every day: exit at C[15:59].")
c.run(N26, {}, [nb_std(10, x=101.50, xbar="12:59")],
      "Removes the rows at or after the calendar close: exit at C[12:59].")
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [std_exec(lv, xbar="12:59", xref="101.50")], "Exit at C[12:59].")

# ========================================================================== A-11
x = Fx("A-11", "A one-minute bar missing among 09:30-09:35, or 09:36")
c = x.case("09:32 missing", "Missing with class G-notrade. Bar 09:35 has the day's early low, "
           "98.80, so that the notebooks' five rows give another stop. " + PRIOR,
           inp([F, day("long", {"09:35": b("100.60 100.80 98.80 100.70")}, omit=["09:32"])],
               gaps=[[D2, "09:32", "G-notrade"]]))
OPEN0 = "an opening bar is missing by a verified class: no order, zero return"
c.run(P4, {}, [zero_day(D2, [VERIF], why=OPEN0)], "F-A1 with SPEC 2.7.")
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [zero_day(D2, [VERIF], why=OPEN0)], "F-A1 with SPEC 2.7.", orders=[])
c.nb("Rows 1 to 5 are 09:30, 09:31, 09:33, 09:34, 09:35: low 98.80. Entry at the open of row 6, "
     "bar 09:36.", entry=100.70, ext=98.80, N=131, ebar="09:36")
c = x.case("09:35 missing", "Missing with class G-notrade. " + PRIOR,
           inp([F, day("long", omit=["09:35"])], gaps=[[D2, "09:35", "G-notrade"]]))
c.run(P4, {}, [zero_day(D2, [VERIF], why="bar 09:35 is a paper file's entry bar: no trade")],
      "F-A1 with SPEC 2.7.")
c.run(XX, X("E0"), [zero_day(D2, [NOPRINT], 1, "99.00", "100.50", "1.50", "risk",
                             why="09:35 is the fill reference at E0: the order is sent and "
                                 "expires at 09:36:00 without a print")],
      "SPEC 2.5, G-notrade.", orders=[o_open("E0", outcome="expired", gap="G-notrade")])
c.run(XX, X("E1"), [std_exec("E1")], "E1 does not read bar 09:35: ordinary trade.",
      orders=[o_open("E1", ref="100.70")])
c.run(XX, X("E2"), [zero_day(D2, [VERIF], why="09:35 is the decision bar of E2, an opening input")],
      "The check on C[09:35] cannot be made: no order.", orders=[])
c.nb("Rows 1 to 5 are 09:30-09:34; row 6 is bar 09:36.", entry=100.70, N=147, ebar="09:36")
c = x.case("09:36 missing", "Missing with class G-notrade. " + PRIOR,
           inp([F, day("long", omit=["09:36"])], gaps=[[D2, "09:36", "G-notrade"]]))
c.run(P4, {}, [std_paper(tflags=["carried_through_notrade"])],
      "Entered at 09:35; the position is carried through 09:36 (SPEC 2.6, F-AX6).")
c.run(XX, X("E0"), [std_exec("E0", tflags=[SA, "carried_through_notrade"])],
      "Entered at 09:35; carried through 09:36.")
c.run(XX, X("E1"), [zero_day(D2, [NOPRINT], 1, "99.00", "100.50", "1.50", "risk",
                             why="the fill-reference bar 09:36 has no print: order expires at "
                                 "09:37:00")],
      "SPEC 2.5, G-notrade.", orders=[o_open("E1", outcome="expired", gap="G-notrade")])
c.run(XX, X("E2"), [std_exec("E2")],
      "Bar 09:36 is between the decision bar and the fill bar of E2: nothing reads it.",
      orders=[o_open("E2", ref="100.80")])
c.nb("Entry at row 6, bar 09:35; the missing row is simply not there.")
c = x.case("five rows only", "Every bar from 09:35 on is missing, with no class. " + PRIOR,
           inp([F, day("long", omit=["09:35-15:59"])]))
c.run(P4, {}, [lost_day(D2, [DQ], ["opening_input"], why="09:35 missing without a class")],
      "SPEC 2.7: no class is treated as G-data.")
c.run(XX, X("E0"), [lost_day(D2, [DQ], ["fill_reference"], 1, "99.00", "100.50", "1.50", "risk",
                             why="the fill reference 09:35 is missing without a class")],
      "SPEC 2.5.", orders=[o_open("E0", outcome=DQ, gap="none")])
c.run(XX, X("E1"), [lost_day(D2, [DQ], ["fill_reference"], 1, "99.00", "100.50", "1.50", "risk",
                             why="the fill reference 09:36 is missing without a class")],
      "SPEC 2.5.", orders=[o_open("E1", outcome=DQ, gap="none")])
c.run(XX, X("E2"), [lost_day(D2, [DQ], ["opening_input"], why="its decision bar is missing")],
      "SPEC 2.7.", orders=[])
c.run(NB, {}, [nb_flat(D2, None, "five rows or fewer: no trade (IC-05)")], "As coded.")
x.ask("SPEC 2.7, 'Code files': a notebook session that touched a missing opening bar 'is listed "
      "with its gap class beside the replication result'. INTERFACE 3.1 has no field for it in a "
      "notebook session and names no flag. Read here: `flags` stays empty.")

# ========================================================================== A-12
HALF = {"09:30": b("50.00 50.10 49.50 49.95"), "09:34": b("50.00 50.30 50.00 50.25"),
        "09:35": b("50.30 50.35 50.25 50.35"), "09:36": b("50.35 50.40 50.35 50.40"),
        "09:37": b("50.40 50.50 50.40 50.50"), "15:59": b("50.50 51.00 50.50 51.00")}
x = Fx("A-12", "Split day for TQQQ")
c = x.case("two for one", "Session 2 trades near 100; before session 3 the fund splits two for "
           "one and trades near 50. Prices are as traded. " + PRIOR,
           inp([F, L, day("long", HALF, segments=[seg("09:30", "09:34", "50.00"),
                                                  seg("09:35", "15:59", "50.50")])]))
p1 = std_paper(D2)
c.run(P4[2:], {}, [p1, paper_day(D3, 1, "49.50", "50.30", "0.80", 315, "58.30", "15:59", "51.00",
                                 "scheduled", A=D(25000) + p1.net)],
      "Session 3 is sized at its own as-traded prices. The step from 102 to 50 is not an event: "
      "no rule reads the previous close and no position is held overnight.")
n1 = nb_std(None)
a = n1.sess["aum"]
c.run(N25, {}, [n1, nb_day(D3, 1, 50.30, 49.50, 315, None, "15:59", 51.00, A=a)], "As coded.")
c.run(N26, {}, [nb_std(10), nb_day(D3, 1, 50.30, 49.50, 315, 10, "15:59", 51.00, A=a)],
      "As coded.")
e1 = std_exec("E1")
c.run(X2, X(), [e1, exec_day(D3, "E1", 1, "49.50", "50.25", "0.75", 336, "50.35", "58.85", "15:59",
                             "51.00", "scheduled", A=D(25000) + e1.net, tflags=[SA],
                             caps=("1.33",))],
      "Session 3: P_ref = 50.25, R_plan = 0.75, twice the share count a pre-split price gives.")
x.na(P4[:2] + X1, "The row is about a TQQQ split. These files read QQQ's own bars.")

# ========================================================================== A-13
B13 = {"09:35": b("100.60 101.00 100.50 100.70")}
C13 = {"09:35": b("100.90 101.00 100.50 100.70")}
x = Fx("A-13", "Change only the open of bar 09:35")
c = x.case("base", "O[09:35] = 100.60. " + PRIOR, inp([F, day("long", B13)]))
c.run(P4, {}, [std_paper()], "Paper files size from O[09:35].")
c.nb("Entry at O[09:35] = 100.60.")
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), [std_exec(lv)], "P_ref = C[09:34] = 100.50.")
c = x.case("changed", "O[09:35] = 100.90; every other field as in the base case. " + PRIOR,
           inp([F, day("long", C13)]))
c.run(P4, {}, [paper_day(D2, 1, "99.00", "100.90", "1.90", 131, "119.90", "15:59", "102.00",
                         "scheduled")],
      "The paper's size does depend on O[09:35]: 156 becomes 131.")
c.nb("Entry at 100.90: the ratio, the size and the levels move with it.", entry=100.90, N=131)
c.run(XX, X("E0"), [exec_day(D2, "E0", 1, "99.00", "100.50", "1.50", 166, "100.90", "119.90",
                             "15:59", "102.00", "scheduled", tflags=[SA])],
      "The fill follows O[09:35]; the share count stays 166.",
      orders=[o_open("E0", ref="100.90")])
for lv in ("E1", "E2"):
    c.run(XX, X(lv), [std_exec(lv)], "Nothing reads O[09:35]: identical to the base case.")

# ========================================================================== A-14
x = Fx("A-14", "Change only the volume of the fill bar")
for name, vol in (("base", 1000), ("volume 5", 5)):
    c = x.case(name, "Bars 09:35, 09:36 and 09:37, the fill bars of every file and level, have a "
               "volume of %d each. The order is 166 shares. " % vol + PRIOR,
               inp([F, day("long", {"09:35": b("100.60 100.70 100.50 100.70", vol),
                                    "09:36": b("100.70 100.80 100.70 100.80", vol),
                                    "09:37": b("100.80 101.00 100.80 101.00", vol)})]))
    w = "No size, price or flag depends on volume (SPEC 2.3)."
    c.run(P4, {}, [std_paper()], w)
    c.nb(w)
    for lv in ("E0", "E1", "E2"):
        c.run(XX, X(lv), [std_exec(lv)], w, orders=[o_open(lv, ref=STD[lv, 1][0])])

# ========================================================================== A-15
x = Fx("A-15", "Bar 09:35 closes beyond the stop")
SKIP = "skipped_through_stop"
REST15 = [seg("09:35", "15:59", "100.00")]
E15 = {"15:59": b("100.00 101.00 100.00 101.00")}


def a15_common(c, d=1):
    k = dict(d=d, xbar="09:35", xref=SIDE[d]["stop"], xtype="stop", ser="resting_level")
    c.run(P4, {}, [std_paper(**k)], "Entered at O[09:35]; the entry bar itself reaches the stop.")
    c.nb("The scan includes the entry row, which reaches the stop.", d=d, xbar="09:35", x="S",
         xtype="stop", ser="resting_level")
    c.run(XX, X("E0"), [std_exec("E0", tflags=(), **k)],
          "Filled at O[09:35], inside the stop; stopped in the fill bar at S less s_stop.")


def a15_e2(c, d, close):
    c.run(XX, X("E2"), [zero_day(D2, [SKIP], d, SIDE[d]["stop"], SIDE[d]["Pref"], "1.50",
                                 why="d*(C[09:35] - S) <= 0 with C[09:35] = %s: no order" % close)],
          "Pre-submission check F-AX1.", orders=[])


def e1_15(d=1):
    e, t, z = ("99.30", "102.30", "101.00") if d == 1 else ("100.70", "97.70", "99.00")
    return exec_day(D2, "E1", d, SIDE[d]["stop"], SIDE[d]["Pref"], "1.50", 166, e, t, "15:59", z,
                    "scheduled", tflags=[SA],
                    caps=CAPS[d])


c = x.case("09:36 opens inside", "C[09:35] = 98.80, beyond the stop 99.00; O[09:36] = 99.30. "
           + PRIOR, inp([F, day("long", dict({"09:35": b("100.60 100.70 98.70 98.80"),
                                              "09:36": b("99.30 99.60 99.20 99.50"),
                                              "09:37": b("99.50 100.00 99.50 100.00")}, **E15),
                                segments=REST15)]))
c.run(XX, X("E1"), [e1_15()], "Bar 09:35 is not an input. The order is sent and filled at O[09:36] "
      "= 99.30: R_real = 0.30, T = 102.30.", orders=[o_open("E1", ref="99.30")])
a15_e2(c, 1, "98.80")
a15_common(c)
c = x.case("09:36 opens beyond", "C[09:35] = 98.80 and O[09:36] = 98.60, both beyond the stop. "
           + PRIOR, inp([F, day("long", dict({"09:35": b("100.60 100.70 98.70 98.80"),
                                              "09:36": b("98.60 98.90 98.40 98.70"),
                                              "09:37": b("98.90 99.50 98.80 99.40")}, **E15),
                                segments=REST15)]))
c.run(XX, X("E1"), [exec_day(D2, "E1", 1, "99.00", "100.50", "1.50", 166, "98.60", None, "09:37",
                             "98.90", "through_stop", "next_bar_open_scenario", tflags=[FTS],
                             adv="98.40")],
      "The order is sent all the same and fills beyond the stop: the case of A-16. Closed at "
      "O[09:37] less s_stop.",
      orders=[o_open("E1", ref="98.60"), o_close("09:36:01", "09:37:00", "98.90", "09:37:00")])
a15_e2(c, 1, "98.80")
a15_common(c)
c = x.case("09:35 closes exactly at the stop", "C[09:35] = 99.00 = S; O[09:36] = 99.30. " + PRIOR,
           inp([F, day("long", dict({"09:35": b("100.60 100.70 98.70 99.00"),
                                     "09:36": b("99.30 99.60 99.20 99.50"),
                                     "09:37": b("99.50 100.00 99.50 100.00")}, **E15),
                       segments=REST15)]))
c.run(XX, X("E1"), [e1_15()], "As the first case.", orders=[o_open("E1", ref="99.30")])
a15_e2(c, 1, "99.00")
a15_common(c)
c = x.case("short", "Mirror of the first case: C[09:35] = 101.20, stop 101.00, O[09:36] = 100.70. "
           + PRIOR, inp([F, day("short", {"09:35": m("100.60 100.70 98.70 98.80"),
                                          "09:36": m("99.30 99.60 99.20 99.50"),
                                          "09:37": m("99.50 100.00 99.50 100.00"),
                                          "15:59": m("100.00 101.00 100.00 101.00")},
                                segments=REST15)]))
c.run(XX, X("E1"), [e1_15(-1)], "Filled at O[09:36] = 100.70: R_real = 0.30, T = 97.70.",
      orders=[o_open("E1", d=-1, ref="100.70")])
a15_e2(c, -1, "101.20")
a15_common(c, -1)

# ========================================================================== A-16

def through(lvl, d, eref, xbar, xref, adv, ser="next_bar_open_scenario", extra=(), **kw):
    """A fill at or beyond the stop on a standard opening range."""
    return exec_day(D2, lvl, d, SIDE[d]["stop"], SIDE[d]["Pref"], "1.50", 166, eref, None, xbar,
                    xref, "through_stop", ser, tflags=[FTS] + list(extra), adv=adv, caps=CAPS[d],
                    **kw)


def gap36(c, d, px, ser="gap_open", nbser="gap_open"):
    """The ordinary output of the files that entered at 09:35 when bar 09:36 is beyond the stop."""
    k = dict(d=d, xbar="09:36", xref=px, xtype="stop", ser=ser)
    c.run(P4, {}, [std_paper(**k)],
          "The rule of this row is the -exec closing order. The paper file is in at O[09:35] and "
          "bar 09:36 takes it out at its open, %s." % px)
    c.nb("Ordinary output: in at bar 09:35, out at the open of bar 09:36.", d=d, xbar="09:36",
         x=float(px), xtype="stop", ser=nbser)


x = Fx("A-16", "E1 fill at O[09:36] beyond the stop")
c = x.case("long", "O[09:36] = 98.70 with the stop at 99.00. L[09:36] = 98.20 lies below O[09:37] = "
           "98.40. " + PRIOR,
           inp([F, day("long", {"09:36": b("98.70 98.90 98.20 98.50"),
                                "09:37": b("98.40 98.90 98.30 98.80"),
                                "09:38": b("98.90 99.30 98.80 99.20")})]))
c.run(XX, X("E1"), [through("E1", 1, "98.70", "09:37", "98.40", "98.20")],
      "R_real = 98.70 - 99.00 = -0.30. The fill stands. SX-next: O[09:37] = 98.40 less s_stop. "
      "SX-adv: min(L[09:36] = 98.20, O[09:37] = 98.40) less s_stop. R_stop is undefined. Entry and "
      "exit use different prints, 98.70 and 98.40.",
      orders=[o_open("E1", ref="98.70"), o_close("09:36:01", "09:37:00", "98.40", "09:37:00")])
c.run(XX, X("E2"), [through("E2", 1, "98.40", "09:38", "98.90", "98.30")],
      "E2: C[09:35] = 100.70 passes the check; the fill at O[09:37] = 98.40 is beyond the stop. "
      "Closed at O[09:38]; SX-adv from L[09:37] = 98.30.",
      orders=[o_open("E2", ref="98.40"), o_close("09:37:01", "09:38:00", "98.90", "09:38:00")])
c.run(XX, X("E0"), [std_exec("E0", xbar="09:36", xref="98.70", xtype="stop", ser="gap_open",
                             tflags=())],
      "E0 was filled inside the stop at 09:35, so this is an ordinary stop exit at a gap.")
gap36(c, 1, "98.70")
c = x.case("long, next open below the fill bar's low", "O[09:37] = 98.10 lies below L[09:36] = "
           "98.20, so SX-adv takes the next open. " + PRIOR,
           inp([F, day("long", {"09:36": b("98.70 98.90 98.20 98.50"),
                                "09:37": b("98.10 98.60 98.00 98.50")})]))
c.run(XX, X("E1"), [through("E1", 1, "98.70", "09:37", "98.10", "98.10")],
      "min(98.20, 98.10) = 98.10: the two scenarios coincide.")
gap36(c, 1, "98.70")
c = x.case("short", "Mirror: O[09:36] = 101.30, H[09:36] = 101.80, O[09:37] = 101.60, stop 101.00. "
           + PRIOR, inp([F, day("short", {"09:36": m("98.70 98.90 98.20 98.50"),
                                          "09:37": m("98.40 98.90 98.30 98.80"),
                                          "09:38": m("98.90 99.30 98.80 99.20")})]))
c.run(XX, X("E1"), [through("E1", -1, "101.30", "09:37", "101.60", "101.80")],
      "R_real = -(101.30 - 101.00) = -0.30. SX-next: O[09:37] + s_stop. SX-adv: max(101.80, "
      "101.60) + s_stop.",
      orders=[o_open("E1", d=-1, ref="101.30"),
              o_close("09:36:01", "09:37:00", "101.60", "09:37:00", d=-1)])
gap36(c, -1, "101.30")
x.withhold("The row says both scenario prices carry `fill_class = conditional_bar_scenario`. The "
           "output has one `exit_class`, that of SX-next; it is stated. There is no field for the "
           "class of the SX-adv price.")

# ========================================================================== A-17
x = Fx("A-17", "Short entry under a short-sale restriction")
SR = "short_restriction"


def sr(why):
    return [zero_day(D2, [SR], -1, "101.00", "99.50", "1.50", why=why)]


def a17_rest(c):
    c.run(P4, {}, [std_paper(d=-1)], "The restriction is a rule of the -exec files only (IC-12 "
          "test 4): ordinary short.")
    c.nb("The notebooks read no restriction: ordinary short.", d=-1)


c = x.case("carried over", "The restriction was triggered in the session before. " + PRIOR,
           inp([F, S], ssr=[{"date": D2, "carried": True}]))
for lv in ("E0", "E1", "E2"):
    c.run(XX, X(lv), sr("known before the open: no short entry"), "Default of SPEC 2.3.", orders=[])
a17_rest(c)
c = x.case("triggered at 09:35:00", "With a feed delay of 1 s it is known at 09:35:01. " + PRIOR,
           inp([F, S], ssr=[{"date": D2, "time": "09:35:00"}]))
c.run(XX, X("E1"), sr("09:35:00 + 1 s = 09:35:01, not later than decision_ts = 09:35:01"),
      "The test is 'not later than', so equality counts.", orders=[])
c.run(XX, X("E0"), sr("all delays are zero: 09:35:00 is not later than 09:35:00"),
      "E0 counts every delay as zero.", orders=[])
a17_rest(c)
c = x.case("triggered at 09:35:02", "Known at 09:35:03 with a feed delay of 1 s. " + PRIOR,
           inp([F, S], ssr=[{"date": D2, "time": "09:35:02"}]))
c.run(XX, X("E1"), [std_exec("E1", d=-1)],
      "decision_ts = 09:35:01: the restriction came after the decision and removes nothing.",
      orders=[o_open("E1", d=-1, ref="99.30")])
c.run(XX, X("E0"), [std_exec("E0", d=-1)], "decision_ts = 09:35:00: triggered later.")
c.run(XX, X("E1", delays("1", "2")), sr("decision_ts = 09:35:03 = 09:35:02 + 1 s: known"),
      "A declared wait of 2 s moves the decision to 09:35:03.", orders=[])
c.run(XX, X("E1", delays("5", "0")), [std_exec("E1", d=-1)],
      "Feed 5 s: the decision is at 09:35:05, after the trigger, but the notice arrives at "
      "09:35:07.")
c.run(XX, X("E2"), sr("E2 decides at 09:36:01; the notice arrived at 09:35:03"),
      "The same rule at the later decision time.", orders=[])
a17_rest(c)
c = x.case("long session", "A carried restriction on a day with an up candle. " + PRIOR,
           inp([F, L], ssr=[{"date": D2, "carried": True}]))
c.run(XX, X("E1"), [std_exec("E1")], "The rule removes short entries only; no flag.")
c.run(P4, {}, [std_paper()], "Ordinary long.")
c.nb("Ordinary long.")

# ========================================================================== A-18
x = Fx("A-18", "Short mirrors of A-3 to A-9 (the long sides are in those files)")
a3(x, -1, "A-3 ")
c = x.case("A-4 one cent", "Opening high 99.91, C[09:34] = O[09:35] = 99.90. " + PRIOR,
           inp([F, day("tight_short")]))
a4_runs(c, -1)
a5(x, -1, "A-5 ")
a6(x, -1, "A-6 ")
a7(x, -1, "A-7 ")
a8(x, -1, "A-8 ")
a9(x, -1, "A-9 ")
x.ask("Notebook files, short side. SPEC 1.3 prints the coded expressions for a long only: "
      "abs(low/entry - 1), entry*(1 - stop), entry*(1 + target_R*stop). The short expressions and "
      "their order of operations are not given. Read here as the plain mirror: abs(high/entry - 1), "
      "entry*(1 + stop), entry*(1 - target_R*stop). It matters only at an exact tie, so no output "
      "is given for A-nb2026, or for A-nb2025 with a target, where the low equals the decimal "
      "target 90.00 (the mirror expression gives 89.99999999999999, which 90.00 would not touch).")

# ========================================================================== A-19
x = Fx("A-19", "Cap binds for a long, a lower cap for a short")
for d, use, cap in ((1, "tight_long", "2.00"), (-1, "tight_short", "1.50")):
    nm = "long" if d == 1 else "short"
    c = x.case(nm, "One-cent planned risk, so the cap sets the size. " + PRIOR, inp([F, day(use)]))
    a4_runs(c, d)
    c.run(XX, X(margin=None, test={"cap": {"long": "2.00", "short": "1.50"}}),
          [tight_exec(D2, d, 499 if d == 1 else 375, cap)],
          "cap_d set by the fixture: 2.00 long, 1.50 short. The %s cap applies." % nm)

# ========================================================================== A-20
x = Fx("A-20", "Fill exactly at the stop")
for d in (1, -1):
    fn = b if d == 1 else m
    S_, E_, X_, V_ = (("99.00", "99.00", "99.20", "98.80") if d == 1 else
                      ("101.00", "101.00", "100.80", "101.20"))
    c = x.case("long" if d == 1 else "short", "O[09:36] = %s = the stop. " % E_ + PRIOR,
               inp([F, day("long" if d == 1 else "short",
                           {"09:36": fn("99.00 99.40 98.80 99.20"),
                            "09:37": fn("99.20 99.80 99.10 99.70")})]))
    c.run(XX, X("E1"), [through("E1", d, E_, "09:37", X_, V_)],
          "R_real = 0: the same treatment as a fill beyond the stop. Closed at O[09:37] = %s with "
          "s_stop; SX-adv from the 09:36 extreme %s." % (X_, V_),
          orders=[o_open("E1", d=d, ref=E_),
                  o_close("09:36:01", "09:37:00", X_, "09:37:00", d=d)])
    c.run(P4, {}, [std_paper(d=d, xbar="09:36", xref=S_, xtype="stop", ser="resting_level")],
          "Entered at 09:35. Bar 09:36 opens exactly at S, which is not beyond it: exit at S.")
    c.nb("Entered at row 6. Bar 09:36 trades beyond the rebuilt stop level: exit at it. Whether "
         "the open counts as beyond the level depends on the last binary digit, so "
         "`stop_exit_ref` is not stated.", d=d, xbar="09:36", x="S", xtype="stop", ser=OMIT)

# ========================================================================== A-21
x = Fx("A-21", "Fill beyond the stop in a bar with one print")
for d in (1, -1):
    fn = b if d == 1 else m
    E_, X_ = ("98.70", "98.45") if d == 1 else ("101.30", "101.55")
    one = fn("98.70 98.70 98.70 98.70", 100)
    c = x.case("long" if d == 1 else "short", "Bar 09:36 is O = H = L = C = %s. " % E_ + PRIOR,
               inp([F, day("long" if d == 1 else "short",
                           {"09:36": one, "09:37": fn("98.45 98.60 98.40 98.50")})]))
    c.run(XX, X("E1"), [through("E1", d, E_, "09:37", X_, X_)],
          "Closed at O[09:37] = %s, not at the only print of the fill bar. The price move is "
          "-0.25 before costs, not zero. SX-adv: the worse of %s and %s." % (X_, E_, X_),
          orders=[o_open("E1", d=d, ref=E_),
                  o_close("09:36:01", "09:37:00", X_, "09:37:00", d=d)])
    gap36(c, d, E_)

# ========================================================================== A-22
x = Fx("A-22", "Fill beyond the stop; the next bar opens back inside")
for d in (1, -1):
    fn = b if d == 1 else m
    E_, X_, V_ = ("98.70", "99.50", "98.60") if d == 1 else ("101.30", "100.50", "101.40")
    c = x.case("long" if d == 1 else "short", "O[09:36] = %s beyond the stop, O[09:37] = %s back "
               "inside it. The day then runs in the trade's favour. " % (E_, X_) + PRIOR,
               inp([F, day("long" if d == 1 else "short",
                           {"09:36": fn("98.70 98.95 98.60 98.90"),
                            "09:37": fn("99.50 100.20 99.40 100.10")})]))
    c.run(XX, X("E1"), [through("E1", d, E_, "09:37", X_, V_)],
          "Still closed at O[09:37] and not re-opened: one trade, a gain. The two scenarios differ "
          "in sign. The flag stays.",
          orders=[o_open("E1", d=d, ref=E_),
                  o_close("09:36:01", "09:37:00", X_, "09:37:00", d=d)])
    gap36(c, d, E_)

# ========================================================================== A-23
x = Fx("A-23", "Fill beyond the stop; the next bar is missing")
BEY = "98.70 98.80 98.30 98.50"


def a23(name, note, omit, extra, gaps=None, halts=None):
    c = x.case(name, note + " O[09:36] = 98.70, stop 99.00, L[09:36] = 98.30. " + PRIOR,
               inp([F, day("long", dict({"09:36": b(BEY)}, **extra), omit=[omit])], gaps=gaps,
                   halts=halts))
    gap36(c, 1, "98.70")
    return c


c = a23("G-halt", "Halt from 09:36:50 to 09:45:00; bars 09:37-09:44 missing.", "09:37-09:44",
        {"09:45": b("98.00 98.40 97.90 98.20")}, [[D2, "09:37-09:44", "G-halt"]],
        [(D2, "09:36:50", "09:45:00")])
c.run(XX, X("E1"), [through("E1", 1, "98.70", "09:45", "98.00", "98.00", "after_halt",
                            ["exit_after_halt"])],
      "The first bar after the resumption opens at 98.00. It takes the place of O[b+1] in both "
      "scenarios: SX-adv = min(98.30, 98.00).",
      orders=[o_open("E1", ref="98.70"),
              o_close("09:36:01", "09:37:00", "98.00", "09:45:00", gap="G-halt")])
c = a23("G-notrade", "Bars 09:37 and 09:38 missing; the next bar is 09:39.", "09:37-09:38",
        {"09:39": b("98.40 98.60 98.20 98.50")}, [[D2, "09:37-09:38", "G-notrade"]])
c.run(XX, X("E1"), [through("E1", 1, "98.70", "09:39", "98.40", "98.30", "delayed",
                            ["exit_ref_delayed"])],
      "The next bar that exists opens at 98.40. SX-adv = min(98.30, 98.40).",
      orders=[o_open("E1", ref="98.70"),
              o_close("09:36:01", "09:37:00", "98.40", "09:39:00", gap="G-notrade")])


def a23_lost(c, gap, why):
    t = open_trade(D2, 1, 166, "09:36", D("98.70"), D("98.71"), PROXY, D("99.00"), None, [FTS])
    c.run(XX, X("E1"), [lost_day(D2, [DQ], ["fill_reference"], 1, "99.00", "100.50", "1.50",
                                 "risk", t=t, why="N = 166; no exit price is assumed")], why,
          orders=[o_open("E1", ref="98.70"),
                  o_close("09:36:01", "09:37:00", None, None, outcome=DQ, gap=gap)])


c = a23("G-data", "Bar 09:37 missing.", "09:37", {}, [[D2, "09:37", "G-data"]])
a23_lost(c, "G-data", "No return is recorded; the trade is listed with its entry only.")
c = a23("no class", "Bar 09:37 missing and not classed.", "09:37", {})
a23_lost(c, "none", "Every gap starts as G-data.")
c = a23("G-notrade to the close", "No bar exists after 09:36; every minute is G-notrade.",
        "09:37-15:59", {}, [[D2, "09:37-15:59", "G-notrade"]])
a23_lost(c, "G-notrade", "No later bar in the session: treated as G-data (SPEC 2.5).")


# ================================================================== A-24, A-25, A-26
def zero_risk(x, d, name, note, bars_, seg1, Pref, R, stop, paper, nbk):
    """paper: (P, R, N, target) or (P, R, None, None). nbk: (entry, ext, N, close)."""
    use = "long" if d == 1 else "short"
    c = x.case(name, note + " " + PRIOR,
               inp([F, day(use, bars_, segments=seg1)]))
    w = "R_plan = d*(C[09:34] - S) = %s*(%s - %s) = %s" % (SIGN[d], Pref, stop, R)
    for lv in ("E0", "E1", "E2"):
        c.run(XX, X(lv), [zero_day(D2, ["no_order_zero_risk"], d, stop, Pref, R, why=w)],
              "No order (F-AX2), whatever bar 09:35 or 09:36 shows.", orders=[])
    P, r, n, t = paper
    close = "%.2f" % nbk[3]
    if n is None:
        c.run(P4, {}, [zero_day(D2, ["no_order_zero_risk"], d, stop, P, r,
                                why="$R from its own entry price O[09:35] = %s is %s" % (P, r))],
              "F-A3 applied to the paper file's entry price.")
    else:
        c.run(P4, {}, [paper_day(D2, d, stop, P, r, n, t, "15:59", close, "scheduled")],
              "F-A3 looks at the paper file's own entry price, O[09:35] = %s: $R = %s, so the "
              "trade is taken." % (P, r))
    for sp, mu in ((N25, None), (N26, 10)):
        c.run(sp, {}, [nb_day(D2, d, nbk[0], nbk[1], nbk[2], mu, "15:59", nbk[3])],
              "As coded: the distance is taken from the entry price O[09:35].")
    return c


# O[09:30] = 98.50 lies below that bar's own low, 99.00.
OP24 = {"09:30": "98.50 100.00 99.00 99.50", "09:34": "99.40 99.50 99.00 99.00"}
IN24 = {"09:35": "99.60 99.80 99.50 99.70", "09:36": "99.70 100.00 99.60 99.90",
        "09:37": "99.90 100.00 99.80 100.00", "15:59": "100.00 101.00 100.00 101.00"}
BY24 = {"09:35": "98.90 99.30 98.85 99.20", "09:36": "99.30 99.50 99.20 99.40",
        "09:37": "99.40 99.60 99.30 99.60", "15:59": "99.60 99.70 99.60 99.70"}


def a24(x, d):
    fn = b if d == 1 else m
    M = (lambda s: s) if d == 1 else (lambda s: "%.2f" % (D(200) - D(s)))
    word = "low" if d == 1 else "high"
    n = "O[09:30] = %s lies beyond that bar's own %s, %s. C[09:34] = %s = the stop." % (
        M("98.50"), word, M("99.00"), M("99.00"))
    zero_risk(x, d, "09:35 opens inside", n + " O[09:35] = %s." % M("99.60"),
              bars(dict(OP24, **IN24), fn),
              [seg("09:30", "09:34", M("99.50")), seg("09:35", "15:59", M("100.00"))],
              M("99.00"), "0", M("99.00"), (M("99.60"), "0.60", 416, M("105.60")),
              (float(M("99.60")), float(M("99.00")), 416, float(M("101.00"))))
    zero_risk(x, d, "09:35 opens beyond", n + " O[09:35] = %s." % M("98.90"),
              bars(dict(OP24, **BY24), fn),
              [seg("09:30", "09:34", M("99.50")), seg("09:35", "15:59", M("99.60"))],
              M("99.00"), "0", M("99.00"), (M("98.90"), "-0.10", None, None),
              (float(M("98.90")), float(M("99.00")), 1011 if d == 1 else 989,
               float(M("99.70"))))


x = Fx("A-24", "Long with zero planned risk")
a24(x, 1)
x = Fx("A-25", "Short with zero planned risk")
a24(x, -1)
x = Fx("A-26", "Negative planned risk, long and short")
zero_risk(x, 1, "long", "C[09:34] = 98.80 lies below that bar's own low, 99.00, and above O[09:30] = "
          "98.50. O[09:35] = 99.60 is inside the stop.",
          bars(dict(dict(OP24, **{"09:34": "99.40 99.50 99.00 98.80"}), **IN24)),
          [seg("09:30", "09:34", "99.50"), seg("09:35", "15:59", "100.00")],
          "98.80", "-0.20", "99.00", ("99.60", "0.60", 416, "105.60"),
          (99.60, 99.00, 416, 101.00))
zero_risk(x, -1, "short", "C[09:34] = 101.20 lies above that bar's own high, 101.00, and below "
          "O[09:30] = 101.50. O[09:35] = 101.30 is beyond the stop.",
          {"09:30": b("101.50 101.00 100.00 100.50"), "09:34": b("100.60 101.00 100.50 101.20"),
           "09:35": b("101.30 101.45 101.20 101.25"), "09:36": b("101.20 101.30 101.00 101.10"),
           "09:37": b("101.10 101.20 101.00 101.00"), "15:59": b("101.00 101.00 100.50 100.50")},
          [seg("09:30", "09:34", "100.50"), seg("09:35", "15:59", "101.00")],
          "101.20", "-0.20", "101.00", ("101.30", "-0.30", None, None),
          (101.30, 101.00, 833, 100.50))

# ========================================================================== A-27
x = Fx("A-27", "09:34 close at the range extreme away from the stop")
for d in (1, -1):
    fn, use = (b, "long") if d == 1 else (m, "short")
    c = x.case(use, "C[09:34] = %s; well-formed bars. " % (
        "100.50 = H1, stop 99.00" if d == 1 else "99.50 = L1, stop 101.00") + PRIOR,
        inp([F, day(use, {"09:34": fn("100.00 100.50 100.00 100.50")})]))
    w = "R_plan = 1.50 > 0: ordinary trade. "
    c.run(P4, {}, [std_paper(d=d)], w + "The paper file's own $R is 1.60.")
    c.nb("Ordinary trade.", d=d)
    for lv in ("E0", "E1", "E2"):
        c.run(XX, X(lv), [std_exec(lv, d=d)], w)

# ========================================================================== A-28
x = Fx("A-28", "Change every field of bar 09:35")


def a28_e1(c):
    c.run(XX, X("E1"), [std_exec("E1")], "Nothing of bar 09:35 is an input: order, size, fill and "
          "result are the same in all three cases.", orders=[o_open("E1", ref="100.70")])


c = x.case("base", "Bar 09:35: 100.60, 100.70, 100.50, 100.70, volume 1000. " + PRIOR, inp([F, L]))
a28_e1(c)
c.run(XX, X("E0"), [std_exec("E0")], "Filled at O[09:35] = 100.60.")
c.run(XX, X("E2"), [std_exec("E2")], "C[09:35] = 100.70 passes the check.")
c.run(P4, {}, [std_paper()], "Entry bar 09:35.")
c.nb("Entry row 09:35.")
c = x.case("changed, close inside the stop", "Bar 09:35: 100.90, 101.30, 100.20, 101.10, volume "
           "5000. " + PRIOR, inp([F, day("long", {"09:35": b("100.90 101.30 100.20 101.10", 5000)})]))
a28_e1(c)
c.run(XX, X("E0"), [exec_day(D2, "E0", 1, "99.00", "100.50", "1.50", 166, "100.90", "119.90",
                             "15:59", "102.00", "scheduled", tflags=[SA])],
      "The fill follows O[09:35] = 100.90; the size is unchanged.")
c.run(XX, X("E2"), [std_exec("E2")], "C[09:35] = 101.10 passes the check: nothing else changes.")
c.run(P4, {}, [paper_day(D2, 1, "99.00", "100.90", "1.90", 131, "119.90", "15:59", "102.00",
                         "scheduled")], "The paper file reads the bar: entry and size change.")
c.nb("The notebook reads the row: entry and size change.", entry=100.90, N=131)
c = x.case("changed, close beyond the stop", "Bar 09:35: 100.20, 100.30, 98.50, 98.90, volume 5000. "
           "The stop is 99.00. " + PRIOR,
           inp([F, day("long", {"09:35": b("100.20 100.30 98.50 98.90", 5000)})]))
a28_e1(c)
c.run(XX, X("E0"), [exec_day(D2, "E0", 1, "99.00", "100.50", "1.50", 166, "100.20", "112.20",
                             "09:35", "99.00", "stop", "resting_level")],
      "Filled at O[09:35] = 100.20 with N = 166, then stopped inside the fill bar.")
c.run(XX, X("E2"), [zero_day(D2, [SKIP], 1, "99.00", "100.50", "1.50",
                             why="C[09:35] = 98.90 is beyond the stop: no order")],
      "The pre-submission check is the only thing that changed.", orders=[])
c.run(P4, {}, [paper_day(D2, 1, "99.00", "100.20", "1.20", 208, "112.20", "09:35", "99.00", "stop",
                         "resting_level")], "Stopped in the entry bar.")
c.nb("Stopped in the entry row.", entry=100.20, N=208, xbar="09:35", x="S", xtype="stop",
     ser="resting_level")

# ========================================================================== A-29
x = Fx("A-29", "Fill-reference bar missing; halt known at the decision")
AFTER = {"09:50": b("100.90 101.00 100.80 101.00")}
NOH = "no_order_halt"


def halt_known(date=D2, unknown=False, A="25000", why="halt known and in force at decision_ts"):
    return zero_day(date, [NOH], 1, "99.00", "100.50", "1.50", why=why, unknown=unknown, A=A)


c = x.case("halt from 09:34:30", "Halt 09:34:30 to 09:50:00; bars 09:35-09:49 missing, class "
           "G-halt. " + PRIOR, inp([F, day("long", AFTER, omit=["09:35-09:49"])],
                                   gaps=[[D2, "09:35-09:49", "G-halt"]],
                                   halts=[(D2, "09:34:30", "09:50:00")]))
c.run(XX, X("E1"), [halt_known()], "Notice at 09:34:31, decision at 09:35:01, resumption at "
      "09:50:00: no opening order is sent (F-AX3).", orders=[])
c.run(XX, X("E0"), [halt_known()], "With zero delays the notice is at 09:34:30 and the decision at "
      "09:35:00: known.", orders=[])
c.run(XX, X("E2"), [zero_day(D2, [VERIF], why="its decision bar 09:35 is missing by a verified "
                             "halt")], "Test 1 of IC-12 comes before the halt test.", orders=[])
c.run(P4, {}, [zero_day(D2, [VERIF], why="its entry bar 09:35 is missing by a verified halt")],
      "The entry bar is an opening input of a paper file (SPEC 2.7).")
c.nb("The notebooks know no halt. Row 6 is bar 09:50.", entry=100.90, N=131, ebar="09:50")

# ========================================================================== A-30
x = Fx("A-30", "Fill-reference bar missing; halt not known at the decision")


def unobs(date=D2, why="the order was sent and no eligible print exists in its lifetime"):
    return lost_day(date, [UNOBS], ["fill_reference"], 1, "99.00", "100.50", "1.50", "risk", why=why)


def reopen_fill(ebar="09:50"):
    return exec_day(D2, "E1", 1, "99.00", "100.50", "1.50", 166, "100.90", "119.90", "15:59",
                    "102.00", "scheduled", tflags=[SA], ebar=ebar)


SGR = {"lifetime_rule": "SG-reopen"}
SGN = {"lifetime_rule": "SG-nextbar"}
CTH, CTN = "carried_through_halt", "carried_through_notrade"
c = x.case("halt begins later", "Halt 09:35:40 to 09:50:20; bars 09:36-09:49 missing, class G-halt. "
           "Bar 09:50 exists and holds prints from 09:50:20 on; it opens at 100.90 and bar 09:51 at "
           "101.10. " + PRIOR,
           inp([F, day("long", {"09:50": b("100.90 101.00 100.80 100.95"),
                                "09:51": b("101.10 101.10 101.00 101.00")}, omit=["09:36-09:49"])],
               gaps=[[D2, "09:36-09:49", "G-halt"]], halts=[(D2, "09:35:40", "09:50:20")]))
c.run(XX, X("E1"), [unobs()], "decision_ts = 09:35:01 is before the halt. Result of record.",
      orders=[o_open("E1", outcome="unobservable", gap="G-halt")])
o = o_open("E1", ref="100.90", gap="G-halt", life="SG-reopen", expiry="09:51:00")
del o["fill_ts"]
c.run(XX, X("E1", over=SGR), [reopen_fill()],
      "First existing bar that ends after 09:50:20 is 09:50 (IC-18): filled at its open, 100.90. "
      "The lifetime runs to the end of that bar. Stop, side and N are not recomputed; R_real = "
      "1.90, T = 119.90.", orders=[o])
c.run(XX, X("E0"), [std_exec("E0", tflags=[SA, CTH])],
      "Filled at O[09:35] before the halt, then carried through it.")
c.run(XX, X("E2"), [halt_known(why="E2 decides at 09:36:01; the notice arrived at 09:35:41 and the "
                               "halt is in force")], "Known at E2's decision time.", orders=[])
c.run(P4, {}, [std_paper(tflags=[CTH])], "Entered at 09:35, carried through the halt (SPEC 2.6).")
c.nb("The missing rows are not there; nothing else changes.")
c = x.case("notice arrives later", "Halt 09:35:02 to 09:50:00; bars 09:36-09:49 missing, class "
           "G-halt. The feed delay is 5 s. " + PRIOR,
           inp([F, day("long", AFTER, omit=["09:36-09:49"])],
               gaps=[[D2, "09:36-09:49", "G-halt"]], halts=[(D2, "09:35:02", "09:50:00")]))
T5 = ("09:35:00", "09:35:05", "09:35:05", "09:35:06", "09:35:07", "09:36:00")
c.run(XX, X("E1", delays("5", "0")), [unobs()],
      "decision_ts = 09:35:05. The halt is in force, but its notice arrives at 09:35:07.",
      orders=[o_open("E1", outcome="unobservable", gap="G-halt", ts=T5)])
c.run(XX, X("E1", delays("5", "0"), over=SGR), [reopen_fill()],
      "Filled at the open of bar 09:50, the first bar after the recorded resumption.",
      orders=[o_open("E1", ref="100.90", gap="G-halt", life="SG-reopen", expiry="09:51:00",
                     fill_ts="09:50:00", ts=T5)])
c.run(XX, X("E1", delays("5", "2")), [halt_known()],
      "A wait of 2 s puts the decision at 09:35:07, when the notice has arrived: known, no order.",
      orders=[])
c.run(P4, {}, [std_paper(tflags=[CTH])], "Entered at 09:35, carried through the halt.")
c.nb("Ordinary output.")
x.ask("`fill_ts` of an SG-reopen fill when the resumption falls inside the bar. SPEC 2.1 says "
      "fill_ts is the time of the proxy price; IC-18 takes the open of bar 09:50 for a resumption "
      "at 09:50:20, so the bar start 09:50:00 lies before trading resumed. INTERFACE 3.4 does not "
      "say which time is written. Left out in the first case; the second case resumes at 09:50:00, "
      "where both readings agree.")

# ========================================================================== A-31
x = Fx("A-31", "Fill-reference bar missing; verified no-trade minute")
c = x.case("G-notrade", "Bars 09:36 and 09:37 missing, class G-notrade. Bar 09:38 opens at 100.90. "
           + PRIOR, inp([F, day("long", {"09:38": b("100.90 101.00 100.80 101.00")},
                                omit=["09:36-09:37"])], gaps=[[D2, "09:36-09:37", "G-notrade"]]))


def expired(date=D2, unknown=False, why="the order expires at the end of the fill-reference "
            "minute; no modelled fill, a zero by convention (H-12)"):
    return zero_day(date, [NOPRINT], 1, "99.00", "100.50", "1.50", "risk", why=why, unknown=unknown)


c.run(XX, X("E1"), [expired()], "notrade_record = zero_no_fill, the default.",
      orders=[o_open("E1", outcome="expired", gap="G-notrade")])
sgn = o_open("E1", ref="100.90", gap="G-notrade", life="SG-nextbar", expiry="09:39:00",
             fill_ts="09:38:00")
c.run(XX, X("E1", over=SGN), [reopen_fill("09:38")],
      "Extended lifetime to the end of bar 09:38; filled at its open. R_real = 1.90, T = 119.90.",
      orders=[sgn])
c.run(XX, X("E1", over={"notrade_record": "nextbar_fill"}), [reopen_fill("09:38")],
      "The next-bar fill as the result of record. The order carries SG-nextbar and its extended "
      "expiry.", orders=[sgn])
c.run(XX, X("E1", over={"notrade_record": "unpriced"}),
      [lost_day(D2, [NOPRINT], ["fill_reference"], 1, "99.00", "100.50", "1.50", "risk",
                why="no return recorded; the flag is kept (IC-24)")],
      "notrade_record = unpriced.", orders=[o_open("E1", outcome="expired", gap="G-notrade")])
c.run(XX, X("E2"), [expired()], "The fill reference of E2, bar 09:37, is missing as well.",
      orders=[o_open("E2", outcome="expired", gap="G-notrade")])
c.run(P4, {}, [std_paper(tflags=[CTN])], "Entered at 09:35, carried through both minutes.")
c.nb("Ordinary output.")
x.ask("`unpriced_context` where a setting, not an unknown input, leaves the session without a return: "
      "`notrade_record = unpriced` here, and `opening_gap_record = unpriced_any` on a verified gap in "
      "A-41 and A-42. INTERFACE 3.1 lists 'the gap_context values of the unknown inputs'; a verified "
      "minute is not unknown. IC-24 and IC-16 give the flag and not the context. Read here: the "
      "context of the missing bar is listed, `fill_reference` or `opening_input`.")

# ========================================================================== A-32
x = Fx("A-32", "Fill-reference bar missing; data gap or no class")
for name, gaps, g in (("G-data", [[D2, "09:36", "G-data"]], "G-data"), ("no class", None, "none")):
    c = x.case(name, "Bar 09:36 missing, %s. Bar 09:37 opens at 100.80. " % (
        "class G-data" if gaps else "with no class supplied") + PRIOR,
        inp([F, day("long", omit=["09:36"])], gaps=gaps))
    lost = lambda: lost_day(D2, [DQ], ["fill_reference"], 1, "99.00", "100.50", "1.50", "risk",
                            why="the gap says nothing about the market; no fill is assumed")
    c.run(XX, X("E1"), [lost()], "SPEC 2.5, G-data.", orders=[o_open("E1", outcome=DQ, gap=g)])
    for ov in (SGN, SGR, {"notrade_record": "nextbar_fill"}):
        o = o_open("E1", outcome=DQ, gap=g)
        del o["lifetime_rule"], o["entry_expiry_ts"]
        c.run(XX, X("E1", over=ov), [lost()], "%s = %s applies to its own gap class only (IC-22): "
              "still no fill at the next observed bar." % list(ov.items())[0], orders=[o])
    ow = "the position is open when bar 09:36 is lost: its state is unknown from there"
    c.run(XX, X("E0"), [lost_day(D2, [DQ], ["open_position"], 1, "99.00", "100.50", "1.50", "risk",
                                 t=std_open("E0"), why=ow)], "At E0 the gap falls after the entry "
          "(SPEC 2.6).", orders=[o_open("E0", ref="100.60")])
    c.run(P4, {}, [lost_day(D2, [DQ], ["open_position"], 1, "99.00", "100.60", "1.60", "risk",
                            t=std_open("P", N=156), why=ow)], "paper_gap_rule = as_exec.")
    c.nb("Notebooks read the rows present: ordinary output.")
x.ask("`lifetime_rule` and `entry_expiry_ts` of an order under a sensitivity that does not apply to "
      "its gap class. IC-22 says the gap is handled as under F-AX3, not whether the order row then "
      "shows the setting's name or F-AX3, or which expiry. The two fields are left out in those "
      "runs.")

# ========================================================================== A-33
x = Fx("A-33", "Declared delays")
c = x.case("four declarations", "Standard long day. " + PRIOR, inp([F, L]))
for lv in ("E1", "E2"):
    c.refused(XX, X(lv, delays("20", "10", "15", "15")), "delay_condition",
              "20 + 10 + 15 + 15 = 60 s: the order is not live strictly before the fill bar.")
    c.refused(XX, X(lv, delays("0", "0", "0", "0")), "delay_condition",
              "The total is zero; the condition is 0 < delay < 60 s.")
    c.refused(XX, X(lv, delays("1", "61")), "delay_condition",
              "The wait alone, 61 s, takes the total past 60 s.")
c.run(XX, X("E1", delays("1", "20.5")), [std_exec("E1")],
      "1 + 20.5 + 1 + 1 = 23.5 s: live at 09:35:23.5, strictly before 09:36:00. The proxy price is "
      "that of any other valid declaration.",
      orders=[o_open("E1", ref="100.70", ts=("09:35:00", "09:35:01", "09:35:21.5", "09:35:22.5",
                                             "09:35:23.5", "09:36:00"))])
c.run(XX, X("E2", delays("1", "20.5")), [std_exec("E2")],
      "Counted from 09:36:00: live at 09:36:23.5, strictly before 09:37:00.",
      orders=[o_open("E2", ref="100.80", ts=("09:36:00", "09:36:01", "09:36:21.5", "09:36:22.5",
                                             "09:36:23.5", "09:37:00"))])
c.run(XX, X("E0", delays("20", "10", "15", "15")), [std_exec("E0")],
      "E0 is exempt: all four delays count as zero, whatever is declared.",
      orders=[o_open("E0", ref="100.60")])
x.na(P4 + NB, "Delays are declared for -exec files only; `delays` is null in a paper or notebook "
     "run.")

# ========================================================================== A-34
x = Fx("A-34", "A sensitivity that finds no later bar")
c = x.case("no resumption", "Halt from 09:35:40, no resumption that day; bars 09:36-15:59 missing, "
           "class G-halt. " + PRIOR, inp([F, day("long", omit=["09:36-15:59"])],
                                         gaps=[[D2, "09:36-15:59", "G-halt"]],
                                         halts=[(D2, "09:35:40", None)]))
c.run(XX, X("E1"), [unobs()], "Result of record, with lifetime_rule = F-AX3.",
      orders=[o_open("E1", outcome="unobservable", gap="G-halt")])
c.run(XX, X("E1", over=SGR), [unobs(why="trading does not resume: no fill under SG-reopen either")],
      "IC-23: the outcome of record for the class; the extended expiry is the close.",
      orders=[o_open("E1", outcome="unobservable", gap="G-halt", life="SG-reopen",
                     expiry="16:00:00")])
c.run(P4, {}, [lost_day(D2, [UNOBS], ["scheduled_exit"], 1, "99.00", "100.60", "1.60", "risk",
                        t=std_open("P", N=156, flags=[CTH]),
                        why="carried through the halt; the halt is in force at the close, so the "
                            "position cannot be closed")],
      "Ordinary output of a paper file: SPEC 2.6, scheduled-exit table, G-halt.")
c.nb("Six rows: entry at row 6, bar 09:35, and exit at that row's close, the last one.",
     xbar="09:35", x=100.70)
c = x.case("no later bar", "Bars 09:36-15:59 missing, class G-notrade. " + PRIOR,
           inp([F, day("long", omit=["09:36-15:59"])], gaps=[[D2, "09:36-15:59", "G-notrade"]]))
c.run(XX, X("E1"), [expired()], "Result of record, with lifetime_rule = F-AX3.",
      orders=[o_open("E1", outcome="expired", gap="G-notrade")])
c.run(XX, X("E1", over=SGN), [expired(why="no later bar exists: no fill under SG-nextbar either")],
      "IC-23: a zero with entry_expired_no_print; the extended expiry is the close.",
      orders=[o_open("E1", outcome="expired", gap="G-notrade", life="SG-nextbar",
                     expiry="16:00:00")])
c.run(P4, {}, [std_paper(xbar="09:35", xref="100.70", xcls=COND,
                         tflags=[CTN, "scheduled_exit_carried"])],
      "Ordinary output of a paper file: carried, then closed at the close of the latest existing "
      "bar, 09:35 (SPEC 2.6).")
c.nb("Six rows: exit at the close of row 6, bar 09:35.", xbar="09:35", x=100.70)

# ========================================================================== A-35
x = Fx("A-35", "A data gap at a fill reference and the second source")
SEC = {"09:36": b("100.75 100.90 100.60 100.80")}
GD36 = [[D2, "09:36", "G-data"]]


def a35_lost(name, note, sec):
    c = x.case(name, note + " " + PRIOR, inp([F, day("long", omit=["09:36"])], gaps=GD36,
                                             second=sec))
    c.run(XX, X("E1"), [lost_day(D2, [DQ], ["fill_reference"], 1, "99.00", "100.50", "1.50", "risk",
                                 why="not recovered: no return is recorded, never a zero")],
          "SPEC 2.5, G-data.", orders=[o_open("E1", outcome=DQ, gap="G-data")])
    c.run(P4, {}, [lost_day(D2, [DQ], ["open_position"], 1, "99.00", "100.60", "1.60", "risk",
                            t=std_open("P", N=156), why="for a paper file the same minute falls in "
                            "an open position")], "SPEC 2.6 read as as_exec.")
    c.nb("The row is absent; ordinary output.")


c = x.case("covered", "Bar 09:36 is missing, class G-data; an unadjusted second source with its own "
           "convention proof has it, opening at 100.75. " + PRIOR,
           inp([F, day("long", omit=["09:36"])], gaps=GD36, second=second(D2, SEC)))
c.run(XX, X("E1"), [exec_day(D2, "E1", 1, "99.00", "100.50", "1.50", 166, "100.75", "118.25",
                             "15:59", "102.00", "scheduled", tflags=[SA], sflags=[REC])],
      "Priced by the ordinary rules at the recovered open: R_real = 1.75, T = 118.25.",
      orders=[o_open("E1", ref="100.75")])
c.run(P4, {}, [std_paper(sflags=[REC])], "The recovered bar is scanned while the position is open "
      "and reaches nothing.")
c.nb("The recovered bar is a row like any other (IC-09, IC-10).", flags=[REC])
a35_lost("not covered", "Bar 09:36 is missing, class G-data; the second source has other minutes of "
         "the day and not this one.", second(D2, {"09:35": b("100.60 100.70 100.50 100.70"),
                                                  "09:37": b("100.80 101.00 100.80 101.00")}))
a35_lost("adjusted second source", "The second source has the bar, but its series is adjusted.",
         second(D2, SEC, adjusted=True))
a35_lost("second source without proof", "The second source has the bar, but no bar-convention "
         "proof.", second(D2, SEC, proof=False))

# ====================================================================== A-36, A-37
WIN = {"10:30": b("101.00 125.00 101.00 120.00")}
G32 = {"09:32": b("100.00 100.10 99.90 100.00")}


def win_paper(date, N=156, A="25000"):
    """Standard long day whose 10:30 bar trades through every target."""
    return std_paper(date, N=N, A=A, xbar="10:30", xref="116.60", xtype="target")


def win_exec(date, N=166, A="25000"):
    return std_exec("E1", date=date, N=N, A=A, xbar="10:30", xref="117.70", xtype="target",
                    tflags=())


def series(x, name, note, rec):
    c = x.case(name, note, inp([L, day("long", WIN), day("long", omit=["09:32"]), L, F],
                               gaps=[[D3, "09:32", "G-data"]],
                               second=second(D3, G32) if rec else None))
    return c


x = Fx("A-36", "An incomplete series whose scenarios keep the sign")
c = series(x, "gap not recovered", "Five sessions: a gain, a larger gain, a G-data opening bar, a "
           "signal, a flat candle.", False)


def incomplete5(r1, r2):
    lo, hi = r1, r2
    return cell("incomplete", 5, 3, own=[D3], eqonly=[D4], eqfrom=D4, headline=None,
                desc=dict(figs([r1, r2], dd=0), n=2, of=5),
                low=figs([r1, r2, lo, lo, ZERO], dd=0), high=figs([r1, r2, hi, hi, ZERO], dd=0))


GAPWHY = "bar 09:32 is missing by a data gap: no order is modelled, no return"
FLATU = "flat candle: no position at any equity, so a zero is recorded; the status stays unknown"
CW = (" Cell: priced sessions 1, 2 and 5; unpriced 3 (its own gap) and 4 (equity). The descriptive "
      "figures cover sessions 1 and 2, before the first unpriced session. OR-low and OR-high give "
      "both unpriced sessions the lower, or the higher, of those two returns; session 5 keeps its "
      "zero. The total return and the mean are positive in all three, and the class is `incomplete` "
      "all the same.")
p1 = std_paper(D1)
p2 = win_paper(D2, 157, D(25000) + p1.net)
pa = p2.sess["A"] + p2.net
c.run(P4, {}, [p1, p2, lost_day(D3, [DQ], ["opening_input"], A=pa, why=GAPWHY),
               std_paper(D4, N=None, A=None), zero_day(D5, d=0, unknown=True, why=FLATU)],
      "Session 2 is sized from 25218.244 and exits at T = 116.60." + CW,
      cell=incomplete5(p1.ret, p2.ret))
e1 = std_exec(date=D1)
e2 = win_exec(D2, 168, D(25000) + e1.net)
ea = e2.sess["A"] + e2.net
c.run(XX, X(), [e1, e2, lost_day(D3, [DQ], ["opening_input"], A=ea, why=GAPWHY),
                std_exec(date=D4, N=None, A=None), zero_day(D5, d=0, unknown=True, why=FLATU)],
      "Session 2 is sized from 25211.318 and exits at T = 117.70." + CW,
      cell=incomplete5(e1.ret, e2.ret))
x.na(NB, "Notebook files have no unpriced session and their `cell` is null (INTERFACE 3.5).")
x.withhold("The H-08 comparison is not produced: its threshold is a USER DECISION (IC-39). Only the "
           "sign of the figures and the class are asserted.")
x.withhold("'Not eligible for a promotion proposal' has no output field. The class and the empty "
           "headline carry it.")
x.ask("The observed range in a compounding cell with a zero recorded after the equity became unknown. "
      "VAL 8.5 takes the lowest and highest return 'among the priced sessions of the same cell', "
      "which would include that zero (session 5 here) and make OR-low use 0. IC-39 takes the range "
      "over the sessions before the first unpriced one. Output written for IC-39, the more specific "
      "passage; it also decides A-45 and A-49.")
x = Fx("A-37", "The same series, every unpriced session recovered")
c = series(x, "gap recovered", "As A-36, with bar 09:32 of session 3 in a usable second source.", True)
p3 = std_paper(D3, N=173, A=pa, sflags=[REC])
p4 = std_paper(D4, N=174, A=pa + p3.net)
p5 = zero_day(D5, d=0, A=p4.sess["A"] + p4.net, why="flat candle")
RW = "Every session is priced; one was recovered. Headline figures over all five returns."
c.run(P4, {}, [p1, p2, p3, p4, p5], RW,
      cell=cell("complete_recovered", 5, 5, rec=[D3],
                headline=figs([p1.ret, p2.ret, p3.ret, p4.ret, ZERO], dd=0)))
e3 = std_exec(date=D3, N=187, A=ea, sflags=[REC])
e4 = std_exec(date=D4, N=188, A=ea + e3.net)
e5 = zero_day(D5, d=0, A=e4.sess["A"] + e4.net, why="flat candle")
c.run(XX, X(), [e1, e2, e3, e4, e5], RW,
      cell=cell("complete_recovered", 5, 5, rec=[D3],
                headline=figs([e1.ret, e2.ret, e3.ret, e4.ret, ZERO], dd=0)))
x.na(NB, "Notebook files have no cell (INTERFACE 3.5).")

# ================================================================ A-38, A-39, A-40, A-51
GAP11 = {"11:05": b("98.50 98.80 98.30 98.60")}
H11 = [(D2, "11:00:00", "11:05:00")]
INSIDE = "Both neighbouring bars lie inside the stop and the target. "
C38 = [
    ("G-halt", "Halt 11:00:00 to 11:05:00; bars 11:00-11:04 missing. Bar 11:05 opens at 98.50, "
     "beyond the stop.", inp([F, day("long", GAP11, omit=["11:00-11:04"])],
                             gaps=[[D2, "11:00-11:04", "G-halt"]], halts=H11)),
    ("G-notrade", "Bar 11:00 missing. " + INSIDE,
     inp([F, day("long", omit=["11:00"])], gaps=[[D2, "11:00", "G-notrade"]])),
    ("G-data", "Bar 11:00 missing. " + INSIDE,
     inp([F, day("long", omit=["11:00"])], gaps=[[D2, "11:00", "G-data"]])),
    ("no class", "Bar 11:00 missing and not classed. " + INSIDE,
     inp([F, day("long", omit=["11:00"])])),
    ("G-halt not covered by the record", "Bars 11:00-11:04 are classed G-halt; the halt record runs "
     "from 11:00:20 to 11:05:00 and so does not cover minute 11:00. " + INSIDE,
     inp([F, day("long", omit=["11:00-11:04"])], gaps=[[D2, "11:00-11:04", "G-halt"]],
         halts=[(D2, "11:00:20", "11:05:00")])),
]
C40 = [
    ("last bar, G-halt", "Halt from 15:59:00 with no resumption; bar 15:59 missing. C[15:58] = "
     "101.30.", [[D2, "15:59", "G-halt"]], [(D2, "15:59:00", None)]),
    ("last bar, G-notrade", "Bar 15:59 missing. C[15:58] = 101.30.", [[D2, "15:59", "G-notrade"]],
     None),
    ("last bar, G-data", "Bar 15:59 missing. C[15:58] = 101.30.", [[D2, "15:59", "G-data"]], None),
    ("last bar, no class", "Bar 15:59 missing and not classed. C[15:58] = 101.30.", None, None)]
B1558 = {"15:58": b("101.00 101.40 101.00 101.30")}
LOSTW = "the position's state is unknown from the missing minute; later bars are not used"


def run38(c, name, paper):
    """The A-38 cases for the -exec files, or for the paper files (A-51)."""
    specs, run = (P4, {}) if paper else (XX, X())
    std = (lambda **k: std_paper(**k)) if paper else (lambda **k: std_exec("E1", **k))
    hold = std_open("P", N=156) if paper else std_open("E1")
    lost = lambda: lost_day(D2, [DQ], ["open_position"], 1, "99.00", "100.60" if paper else "100.50",
                            "1.60" if paper else "1.50", "risk", t=hold, why=LOSTW)
    extra = [] if paper else [SA]
    if name == "G-halt":
        c.run(specs, run, [std(xbar="11:05", xref="98.50", xtype="stop", ser="gap_open",
                               tflags=[CTH])],
              "Carried through the halt; bar 11:05 is tested by the ordinary rules and opens beyond "
              "the stop: exit at its open.")
    elif name == "G-notrade":
        c.run(specs, run, [std(tflags=[CTN] + extra)], "Carried; the day ends in the ordinary way.")
    else:
        c.run(specs, run, [lost()], {
            "G-data": "No return is recorded, although the bars on both sides are inside.",
            "no class": "Every gap starts as G-data."}.get(
                name, "IC-19: the uncovered minute 11:00 is G-data, so the state is unknown."))


def run40(c, name, paper):
    specs, run = (P4, {}) if paper else (XX, X())
    hold = std_open("P", N=156) if paper else std_open("E1")
    P_, R_ = ("100.60", "1.60") if paper else ("100.50", "1.50")
    if name == "last bar, G-halt":
        c.run(specs, run, [lost_day(D2, [UNOBS], ["scheduled_exit"], 1, "99.00", P_, R_, "risk",
                                    t=hold, why="the halt is in force at the close: the position "
                                    "cannot be closed in the session")], "SPEC 2.6, scheduled exit.")
    elif name == "last bar, G-notrade":
        k = dict(xbar="15:58", xref="101.30", tflags=["scheduled_exit_carried"], xcls=COND)
        c.run(specs, run, [std_paper(**k) if paper else std_exec("E1", **k)],
              "The close of the latest existing bar, 15:58, stands in%s." % (
                  "" if paper else "; s_out is charged as on any scheduled exit"))
    else:
        c.run(specs, run, [lost_day(D2, [DQ], ["scheduled_exit"], 1, "99.00", P_, R_, "risk",
                                    t=hold, why="no exit price is assumed")],
              "SPEC 2.6, scheduled exit.")


x = Fx("A-38", "A bar is missing while a position is open")
for nm, note, data in C38:
    c = x.case(nm, note + " " + PRIOR, data)
    run38(c, nm, False)
    if nm == "G-halt":
        c.nb("Rows present only: row 11:05 opens beyond the stop.", xbar="11:05", x=98.50,
             xtype="stop", ser="gap_open")
    else:
        c.nb("Rows present only: ordinary output.")
x.na(P4, "The paper files' outputs for these inputs rest on H-18 and are in A-51.")

x = Fx("A-39", "A data gap after the exit; a recovered gap in an open position")
c = x.case("gap after the exit", "Stopped at 10:30; bar 11:00 is then missing, class G-data. "
           + PRIOR, inp([F, day("long", bars(STOPBAR), omit=["11:00"])],
                        gaps=[[D2, "11:00", "G-data"]]))
k = dict(xbar="10:30", xref="99.00", xtype="stop", ser="resting_level")
c.run(XX, X(), [std_exec("E1", tflags=(), **k)], "The position closed at 10:30: no effect, no flag.")
c.run(P4, {}, [std_paper(**k)], "No effect, no flag.")
c.nb("Ordinary output.", xbar="10:30", x="S", xtype="stop", ser="resting_level")
c = x.case("recovered bar reaches the stop", "Bar 11:00 is missing, class G-data; the second source "
           "has it with a low of 98.90. The bars on both sides lie inside. " + PRIOR,
           inp([F, day("long", omit=["11:00"])], gaps=[[D2, "11:00", "G-data"]],
               second=second(D2, {"11:00": b("100.90 101.00 98.90 100.80")})))
k = dict(xbar="11:00", xref="99.00", xtype="stop", ser="resting_level", sflags=[REC])
c.run(XX, X(), [std_exec("E1", tflags=(), **k)], "Priced by the ordinary rules: the recovered bar "
      "opens inside and trades through the stop.")
c.run(P4, {}, [std_paper(**k)], "The same, at the paper file's own prices.")
c.nb("The recovered row is scanned like any other.", xbar="11:00", x="S", xtype="stop",
     ser="resting_level", flags=[REC])

x = Fx("A-40", "The last regular bar is missing")
for nm, note, gaps, halts in C40:
    c = x.case(nm, note + " " + PRIOR, inp([F, day("long", B1558, omit=["15:59"])], gaps=gaps,
                                           halts=halts))
    run40(c, nm, False)
    c.nb("Rows present only: the last row is 15:58.", xbar="15:58", x=101.30)
x.na(P4, "The paper files' outputs for these inputs rest on H-18 and are in A-51.")

# ========================================================================== A-41
x = Fx("A-41", "A bar among 09:30-09:34 is missing")
ANY = {"opening_gap_record": "unpriced_any"}
H32 = [(D2, "09:32:00", "09:33:00")]


def openers(c, day_, why, levels=("E1",)):
    c.run(P4, {}, [day_], why)
    for lv in levels:
        c.run(XX, X(lv), [day_], why, orders=[])


def openers_any(c):
    dd = lost_day(D2, [DQ], ["opening_input"], why="unpriced_any: no return, whatever the class")
    c.run(P4, {"overrides": ANY}, [dd], "IC-16.")
    c.run(XX, X("E1", over=ANY), [dd], "IC-16.", orders=[])


NB41 = dict(entry=100.70, N=147, ebar="09:36")
NB41W = "Rows 1 to 5 are the next rows present; row 6 is bar 09:36."
verified = lambda: zero_day(D2, [VERIF], why=OPEN0)
gone = lambda: lost_day(D2, [DQ], ["opening_input"], why="no order is modelled and no return is "
                        "recorded")
for nm, g, h, fn_, w in (
        ("G-halt", "G-halt", H32, verified, "Verified: a system with complete data had no bar either."),
        ("G-notrade", "G-notrade", None, verified, "Verified: no print in that minute."),
        ("G-data", "G-data", None, gone, "The market may have traded."),
        ("no class", None, None, gone, "No class supplied is treated as G-data.")):
    c = x.case(nm, "Bar 09:32 is missing%s. " % (
        "; halt record 09:32:00 to 09:33:00" if h else "") + PRIOR,
        inp([F, day("long", omit=["09:32"])], gaps=[[D2, "09:32", g]] if g else None, halts=h))
    openers(c, fn_(), w, ("E0", "E1", "E2") if nm in ("G-notrade", "G-data") else ("E1",))
    openers_any(c)
    c.nb(NB41W, **NB41)
c = x.case("G-data, recovered", "Bar 09:32 is missing, class G-data. The second source has it, with "
           "a low of 98.90, below every other opening low. " + PRIOR,
           inp([F, day("long", omit=["09:32"])], gaps=[[D2, "09:32", "G-data"]],
               second=second(D2, {"09:32": b("100.00 100.10 98.90 100.00")})))
R41 = "The recovered bar sets the opening low, 98.90, so the stop is 98.90. "
c.run(P4, {}, [paper_day(D2, 1, "98.90", "100.60", "1.70", 147, "117.60", "15:59", "102.00",
                         "scheduled", sflags=[REC])], R41 + "$R = 1.70.")
c.run(XX, X(), [exec_day(D2, "E1", 1, "98.90", "100.50", "1.60", 156, "100.70", "118.70", "15:59",
                         "102.00", "scheduled", tflags=[SA], sflags=[REC])],
      R41 + "R_plan = 1.60, R_real = 1.80, T = 118.70.", orders=[o_open("E1", N=156, ref="100.70")])
c.run(XX, X("E1", over=ANY),
      [exec_day(D2, "E1", 1, "98.90", "100.50", "1.60", 156, "100.70", "118.70", "15:59", "102.00",
                "scheduled", tflags=[SA], sflags=[REC])],
      "unpriced_any speaks of missing bars. After recovery the bar is there.")
c.nb("The recovered row is one of the first five.", ext=98.90, N=147, flags=[REC])
c = x.case("one verified, one G-data", "Bar 09:31 is missing with class G-notrade and bar 09:33 with "
           "class G-data. " + PRIOR,
           inp([F, day("long", omit=["09:31", "09:33"])],
               gaps=[[D2, "09:31", "G-notrade"], [D2, "09:33", "G-data"]]))
openers(c, gone(), "One G-data bar makes the session G-data.")
openers_any(c)
c.nb("Rows 1 to 5 are 09:30, 09:32, 09:34, 09:35, 09:36; row 6 is bar 09:37.", entry=100.80, N=138,
     ebar="09:37")

# ========================================================================== A-42
x = Fx("A-42", "Bar 09:35 is missing")


def a42(nm, note, gaps=None, halts=None, sec=None, omit=("09:35",)):
    return x.case(nm, note + " " + PRIOR, inp([F, day("long", omit=list(omit))], gaps=gaps,
                                              halts=halts, second=sec))


def pe2(c, day_, why):
    c.run(P4, {}, [day_], why)
    c.run(XX, X("E2"), [day_], why, orders=[])


def pe2_any(c):
    dd = lost_day(D2, [DQ], ["opening_input"], why="unpriced_any: no return, whatever the class")
    c.run(P4, {"overrides": ANY}, [dd], "IC-16.")
    c.run(XX, X("E2", over=ANY), [dd], "IC-16.", orders=[])


def e1_same(c, sf=()):
    c.run(XX, X("E1"), [std_exec("E1")], "E1 does not read bar 09:35: ordinary trade, no flag.",
          orders=[o_open("E1", ref="100.70")])


OPN = "An opening input of a paper file (entry bar) and of E2 (decision bar): as A-41."
c = a42("G-halt", "Bar 09:35 missing, class G-halt; halt record 09:35:00 to 09:36:00.", [[D2, "09:35", "G-halt"]],
        [(D2, "09:35:00", "09:36:00")])
pe2(c, verified(), OPN)
pe2_any(c)
c.run(XX, X("E1"), [halt_known()], "The absence itself does not matter to E1. The cause does: the "
      "halt is in force at decision_ts = 09:35:01, and its notice arrived at 09:35:01 (A-53).",
      orders=[])
c.nb(NB41W, **NB41)
c = a42("G-notrade", "Bar 09:35 missing, class G-notrade.", [[D2, "09:35", "G-notrade"]])
pe2(c, verified(), OPN)
pe2_any(c)
e1_same(c)
c.nb(NB41W, **NB41)
c = a42("G-data", "Bar 09:35 missing, class G-data.", [[D2, "09:35", "G-data"]])
pe2(c, gone(), OPN)
pe2_any(c)
e1_same(c)
c.run(XX, X("E1", over=ANY), [std_exec("E1")], "unpriced_any concerns opening inputs; bar 09:35 is "
      "not one at E1.")
c.nb(NB41W, **NB41)
c = a42("no class", "Bar 09:35 missing and not classed.")
pe2(c, gone(), OPN)
e1_same(c)
c.nb(NB41W, **NB41)
c = a42("G-data, recovered", "Bar 09:35 missing, class G-data. The second source has bar 09:35, opening at 100.65.",
        [[D2, "09:35", "G-data"]], sec=second(D2, {"09:35": b("100.65 100.75 100.55 100.70")}))
c.run(P4, {}, [paper_day(D2, 1, "99.00", "100.65", "1.65", 151, "117.15", "15:59", "102.00",
                         "scheduled", sflags=[REC])], "Entry at the recovered open.")
c.run(XX, X("E2"), [std_exec("E2", sflags=[REC])], "The recovered close 100.70 is read by the check.")
e1_same(c)
c.nb("The recovered bar is row 6.", entry=100.65, N=151, flags=[REC])
c = a42("one verified, one G-data", "Bar 09:33 is missing with class G-notrade and bar 09:35 with "
        "class G-data.", [[D2, "09:33", "G-notrade"], [D2, "09:35", "G-data"]],
        omit=("09:33", "09:35"))
pe2(c, gone(), "One G-data bar among the opening inputs makes the session G-data.")
c.run(XX, X("E1"), [verified()], "For E1 only bar 09:33 is an opening input, and it is verified.",
      orders=[])
c.nb("Rows 1 to 5 are 09:30, 09:31, 09:32, 09:34, 09:36; row 6 is bar 09:37.", entry=100.80, N=138,
     ebar="09:37")
c = x.case("flat first candle, G-data", "C[09:34] = O[09:30] and bar 09:35 is missing, class G-data. "
           + PRIOR, inp([F, day("flat", omit=["09:35"])], gaps=[[D2, "09:35", "G-data"]]))
pe2(c, gone(), "IC-12 puts the opening-bar test before the test d = 0, and the first that applies "
    "fixes the outcome.")
c.run(XX, X("E1"), [zero_day(D2, d=0, why="d = 0: no order")], "Bar 09:35 is not an input.",
      orders=[])
c.run(NB, {}, [nb_flat(D2, 0, "close of row 5 equals open of row 1: no trade")], "As coded.")
x.ask("Flat first candle with bar 09:35 missing by a data gap (paper files, E2). The table of SPEC "
      "2.7 and IC-12 (opening bars first) record no return. The Principle of the same section says a "
      "no-trade day is a zero when a system holding complete data would also not have traded, 'true "
      "of a rule outcome, such as d = 0', and d is fixed by 09:30-09:34 alone; IC-14 reads the "
      "Strategy B case that way. Output written for IC-12, the more specific passage.")

# ========================================================================== A-43
x = Fx("A-43", "One session with a missing opening bar in a series")
for nm, g, h in (("G-data", "G-data", None), ("G-halt", "G-halt", [(D2, "09:32:00", "09:33:00")])):
    c = x.case(nm, "Three sessions: a gain; bar 09:32 missing, class %s; a loss at the stop." % g,
               inp([L, day("long", omit=["09:32"]), day("long", bars(STOPBAR))],
                   gaps=[[D2, "09:32", g]], halts=h))
    p1, e1 = std_paper(D1), std_exec(date=D1)
    pa, ea = D(25000) + p1.net, D(25000) + e1.net
    k = dict(xbar="10:30", xref="99.00", xtype="stop", ser="resting_level")
    if g == "G-data":
        for sp, run, one, two, last in (
                (P4, {}, p1, lost_day(D2, [DQ], ["opening_input"], A=pa, why=GAPWHY),
                 std_paper(D3, N=None, A=None, **k)),
                (XX, X(), e1, lost_day(D2, [DQ], ["opening_input"], A=ea, why=GAPWHY),
                 std_exec(date=D3, N=None, A=None, tflags=(), **k))):
            c.run(sp, run, [one, two, last],
                  "One unpriced session is enough: `incomplete`, no headline. Session 3 is read with "
                  "unknown equity.",
                  cell=cell("incomplete", 3, 1, own=[D2], eqonly=[D3], eqfrom=D3,
                            desc=dict(figs([one.ret], dd=0), n=1, of=3),
                            low=figs([one.ret] * 3, dd=0), high=figs([one.ret] * 3, dd=0)))
    else:
        for sp, run, one, two, last in (
                (P4, {}, p1, zero_day(D2, [VERIF], A=pa, why=OPEN0), std_paper(D3, N=157, A=pa, **k)),
                (XX, X(), e1, zero_day(D2, [VERIF], A=ea, why=OPEN0),
                 std_exec(date=D3, N=168, A=ea, tflags=(), **k))):
            c.run(sp, run, [one, two, last],
                  "The day is a zero, listed by its flag; the equity is known throughout.",
                  cell=cell("complete", 3, 3, headline=figs([one.ret, ZERO, last.ret])))
x.na(NB, "Notebook files have no unpriced session and no cell.")
x.ask("`max_drawdown`: SPEC, IC-39 and INTERFACE 3.5 say what it is measured on and not its sign or "
      "unit (a positive fraction of the peak, or a negative return from it). In a `fre` run it is not "
      "said whether the fall is divided by the peak. The figure is stated only where it is zero "
      "under every reading, and left out of the headline here, where session 3 loses.")

# ================================================================ A-44 to A-50, A-47
WL = day("long", WIN)
G11 = day("long", omit=["11:00"])
G32D = day("long", omit=["09:32"])
SHORT3 = ("Session 3 reads `unknown`: everything per share is formed, there is no share count and no "
          "dollar result, and no return is recorded.")


def s1_exec():
    return win_exec(D1)


def s2_exec_gap():
    s1 = s1_exec()
    return lost_day(D2, [DQ], ["open_position"], 1, "99.00", "100.50", "1.50", "risk",
                    A=D(25000) + s1.net, t=std_open("E1", D2, N=185),
                    why="A = 25000 + 2819.178 = 27819.178; N = floor(278.19178/1.50 = 185.46) = 185, "
                        "not the 166 of A_0; then " + LOSTW)


def s1_paper():
    return win_paper(D1)


def s2_paper_gap():
    return lost_day(D2, [DQ], ["opening_input"], A=D(25000) + s1_paper().net,
                    why="A = 25000 + 2495.844 = 27495.844, known; " + GAPWHY)


X44 = [WL, G11]
GX = [D2, "11:00", "G-data"]
GP = [D2, "09:32", "G-data"]
ONE = (" Cell: session 1 is the only priced session before the change; with one value both "
       "scenarios repeat it, so the deviation is zero and the volatility and Sharpe figures are "
       "empty.")


def cell3(r1):
    return cell("incomplete", 3, 1, own=[D2], eqonly=[D3], eqfrom=D3,
                desc=dict(figs([r1], dd=0), n=1, of=3), low=figs([r1] * 3, dd=0),
                high=figs([r1] * 3, dd=0))


x = Fx("A-44", "Equity after a session with no recorded return")
c = x.case("-exec", "Session 1: long, target reached. Session 2: long, bar 11:00 missing with G-data "
           "while the position is open. Session 3: short signal, complete data.",
           inp(X44 + [S], gaps=[GX]))
c.run(XX, X(), [s1_exec(), s2_exec_gap(), std_exec(date=D3, d=-1, N=None, A=None)], SHORT3 + ONE,
      orders=[o_open(date=D1, ref="100.70"), o_open(date=D2, N=185, ref="100.70"),
              o_open(date=D3, d=-1, N=None, ref="99.30")], cell=cell3(s1_exec().ret))
c = x.case("paper", "Session 1: long, target reached. Session 2: opening bar 09:32 missing with "
           "G-data. Session 3: short signal, complete data.", inp([WL, G32D, S], gaps=[GP]))
c.run(P4, {}, [s1_paper(), s2_paper_gap(), std_paper(D3, -1, N=None, A=None)], SHORT3 + ONE,
      cell=cell3(s1_paper().ret))
x.na(NB, "Notebook files have no unpriced session; SPEC 0.3 changes nothing in them.")

x = Fx("A-45", "The equity status does not come back")
T1 = day("tight_long")


def cell4(r1):
    return cell("incomplete", 4, 2, own=[D2], eqonly=[D4], eqfrom=D3,
                desc=dict(figs([r1], dd=0), n=1, of=4),
                low=figs([r1, r1, ZERO, r1], dd=0), high=figs([r1, r1, ZERO, r1], dd=0))


W45 = ("Session 3 is a zero at any equity and is recorded; its row keeps `unknown`. Session 4 has a "
       "signal and is unpriced. Its planned risk is one cent, so the cap term is the smaller one at "
       "any equity (`cap_bound`).")
c = x.case("-exec", "Sessions 1 and 2 as in A-44; session 3 flat; session 4 a signal with a one-cent "
           "planned risk.", inp(X44 + [F, T1], gaps=[GX]))
c.run(XX, X(), [s1_exec(), s2_exec_gap(), zero_day(D3, d=0, unknown=True, why=FLATU),
                tight_exec(D4, 1, None, "4.00", A=None)], W45, cell=cell4(s1_exec().ret),
      orders=[o_open(date=D1, ref="100.70"), o_open(date=D2, N=185, ref="100.70"),
              o_open(date=D4, N=None, ref="100.11")])
c = x.case("paper", "Sessions 1 and 2 as in the paper case of A-44; then the same two sessions.",
           inp([WL, G32D, F, T1], gaps=[GP]))
c.run(P4, {}, [s1_paper(), s2_paper_gap(), zero_day(D3, d=0, unknown=True, why=FLATU),
               tight_paper(D4, 1, None, A=None)], W45, cell=cell4(s1_paper().ret))
x.na(NB, "Notebook files have no unpriced session; SPEC 0.3 changes nothing in them.")

x = Fx("A-46", "The gap of session 2 recovered")
W46 = "Every session is priced and `known`; session 3 is sized from the equity after session 2."
c = x.case("-exec", "As A-44, with bar 11:00 of session 2 in a usable second source.",
           inp(X44 + [S], gaps=[GX], second=second(D2, {"11:00": b("101.00 101.20 100.80 101.00")})))
e1 = s1_exec()
e2 = std_exec(date=D2, N=185, A=D(25000) + e1.net, sflags=[REC])
e3 = std_exec(date=D3, d=-1, N=187, A=e2.sess["A"] + e2.net)
c.run(XX, X(), [e1, e2, e3], W46, cell=cell("complete_recovered", 3, 3, rec=[D2],
                                           headline=figs([e1.ret, e2.ret, e3.ret], dd=0)))
c = x.case("paper", "As A-44, with bar 09:32 of session 2 in a usable second source.",
           inp([WL, G32D, S], gaps=[GP], second=second(D2, G32)))
p1 = s1_paper()
p2 = std_paper(D2, N=171, A=D(25000) + p1.net, sflags=[REC])
p3 = std_paper(D3, -1, N=173, A=p2.sess["A"] + p2.net)
c.run(P4, {}, [p1, p2, p3], W46, cell=cell("complete_recovered", 3, 3, rec=[D2],
                                          headline=figs([p1.ret, p2.ret, p3.ret], dd=0)))
x.na(NB, "Notebook files have no unpriced session and no cell.")

x = Fx("A-47", "The companion with fixed reference equity")
FRE = {"equity_rule": "fre"}
W47 = ("fre: every session is sized from A_ref = 25000 and read as `known`; the returns are over "
       "A_ref. Session 2 stays unpriced and the cell incomplete. Total return is the sum of the "
       "returns.")


def cell_fre(r1, r3):
    return cell("incomplete", 3, 2, own=[D2], desc=dict(figs([r1, r3], dd=0, fre=True), n=2, of=3),
                low=figs([r1, r3, r3], dd=0, fre=True), high=figs([r1, r1, r3], dd=0, fre=True))


c = x.case("-exec", "The series of A-44.", inp(X44 + [S], gaps=[GX]))
e3 = std_exec(date=D3, d=-1)
c.run(XX, X(over=FRE), [s1_exec(), lost_day(D2, [DQ], ["open_position"], 1, "99.00", "100.50", "1.50",
                                            "risk", t=std_open("E1", D2),
                                            why="N = 166 from A_ref; then " + LOSTW), e3], W47,
      cell=cell_fre(s1_exec().ret, e3.ret))
c.run(XX, X(), [s1_exec(), s2_exec_gap(), std_exec(date=D3, d=-1, N=None, A=None)],
      "The compounding file on the same data: session 3 stays unpriced, and no figure of the "
      "companion enters its cell.", cell=cell3(s1_exec().ret))
c = x.case("paper", "The paper series of A-44.", inp([WL, G32D, S], gaps=[GP]))
p3 = std_paper(D3, -1)
c.run(P4, {"overrides": FRE}, [s1_paper(), lost_day(D2, [DQ], ["opening_input"], why=GAPWHY), p3],
      W47, cell=cell_fre(s1_paper().ret, p3.ret))
c.run(P4, {}, [s1_paper(), s2_paper_gap(), std_paper(D3, -1, N=None, A=None)],
      "The compounding file on the same data.", cell=cell3(s1_paper().ret))
x.na(NB, "The notebook files have no `equity_rule` setting.")
x.withhold("The trial-ledger row of its own and the class `sensitivity` are properties of the trial "
           "ledger, not of a run's output; no field states them here.")

EXEC_ONLY = "The row names the -exec file."
x = Fx("A-48", "A data gap in an open position, read with unknown equity")
c = x.case("two gaps", "Sessions 1 and 2 as in A-44. Session 3: short signal, bar 11:00 missing with "
           "G-data while the position is open.",
           inp(X44 + [day("short", omit=["11:00"])], gaps=[GX, [D3, "11:00", "G-data"]]))
r1 = s1_exec().ret
c.run(XX, X(), [s1_exec(), s2_exec_gap(),
                lost_day(D3, [DQ], ["open_position"], -1, "101.00", "99.50", "1.50", "risk", A=None,
                         t=std_open("E1", D3, -1, N=None), why="no N and no exit: " + LOSTW)],
      "Session 3 carries both flags and is counted once. It has a reason of its own, so it is not "
      "among the sessions unpriced only through equity.",
      orders=[o_open(date=D1, ref="100.70"), o_open(date=D2, N=185, ref="100.70"),
              o_open(date=D3, d=-1, N=None, ref="99.30")],
      cell=cell("incomplete", 3, 1, own=[D2, D3], eqfrom=D3, desc=dict(figs([r1], dd=0), n=1, of=3),
                low=figs([r1] * 3, dd=0), high=figs([r1] * 3, dd=0)))
x.na(P4 + NB, EXEC_ONLY + " The paper files' handling of the two gaps apart is in A-44 and A-51; the "
     "notebook files have no unpriced session.")

x = Fx("A-49", "Zeros and non-zeros under unknown equity")
HIGH = day("long", {"09:30": b("1000.00 1010.00 700.00 1000.00"),
                    "09:34": b("1000.00 1010.00 1000.00 1005.00"),
                    "09:35": b("1005.00 1007.00 1004.00 1006.00"),
                    "09:36": b("1006.00 1008.00 1005.00 1007.00"),
                    "09:37": b("1007.00 1010.00 1006.00 1010.00"),
                    "15:59": b("1010.00 1020.00 1010.00 1020.00")},
           segments=[seg("09:30", "09:34", "1000.00"), seg("09:35", "15:59", "1010.00")])
Z49 = "No position would be opened at any equity: a zero, recorded, beside `equity_status = unknown`."
OO = [o_open(date=D1, ref="100.70"), o_open(date=D2, N=185, ref="100.70")]
c0 = lambda: [s1_exec(), s2_exec_gap()]


def cz(r1):
    return cell("incomplete", 3, 2, own=[D2], eqfrom=D3, desc=dict(figs([r1], dd=0), n=1, of=3),
                low=figs([r1, r1, ZERO], dd=0), high=figs([r1, r1, ZERO], dd=0))


c = x.case("(a) zero planned risk", "Session 3 is the first case of A-24.",
           inp(X44 + [day("long", bars(dict(OP24, **IN24)),
                          segments=[seg("09:30", "09:34", "99.50"), seg("09:35", "15:59", "100.00")])],
               gaps=[GX]))
c.run(XX, X(), c0() + [zero_day(D3, ["no_order_zero_risk"], 1, "99.00", "99.00", "0", unknown=True,
                                why="R_plan = 99.00 - 99.00 = 0")], Z49, orders=OO, cell=cz(r1))
c = x.case("(b) halt known", "Session 3 is the case of A-29.",
           inp(X44 + [day("long", AFTER, omit=["09:35-09:49"])],
               gaps=[GX, [D3, "09:35-09:49", "G-halt"]], halts=[(D3, "09:34:30", "09:50:00")]))
c.run(XX, X(), c0() + [halt_known(D3, unknown=True)], Z49, orders=OO, cell=cz(r1))
c = x.case("(c) order expires", "Session 3: the fill-reference bar 09:36 is missing with G-notrade.",
           inp(X44 + [day("long", omit=["09:36"])], gaps=[GX, [D3, "09:36", "G-notrade"]]))
c.run(XX, X(), c0() + [expired(D3, unknown=True)], Z49 + " The order row has no share count.",
      orders=OO + [o_open(date=D3, N=None, outcome="expired", gap="G-notrade")], cell=cz(r1))
c = x.case("(d) very large planned risk", "Session 3: P_ref = 1005.00, stop 700.00, R_plan = 305.00. "
           "One share needs an equity of 30500.", inp(X44 + [HIGH], gaps=[GX]))
c.run(XX, X(), c0() + [exec_day(D3, "E1", 1, "700.00", "1005.00", "305.00", None, "1006.00",
                                "4066.00", "15:59", "1020.00", "scheduled", A=None, tflags=[SA])],
      "Whether the count is zero depends on the missing equity, so this is not a zero: "
      "`equity_unknown`, no return.", orders=OO + [o_open(date=D3, N=None, ref="1006.00")],
      cell=cell3(r1))
x.na(P4 + NB, EXEC_ONLY + " Cases (b) and (c) cannot arise in a paper file (it has no halt test and "
     "no opening order that expires); the notebook files have no unpriced session.")

x = Fx("A-50", "The first session of the run has no recorded return")
c = x.case("first session", "Session 1: long, bar 11:00 missing with G-data while the position is "
           "open. Sessions 2 and 3: a long and a short signal, complete data.",
           inp([G11, L, S], gaps=[[D1, "11:00", "G-data"]]))
W50 = ("Session 1 reads A_0 = 25000 and is unpriced; every later session reads `unknown` and has no "
       "share count.")
CC = cell("incomplete", 3, 0, own=[D1], eqonly=[D2, D3], eqfrom=D2, partial=True)
c.run(XX, X(), [lost_day(D1, [DQ], ["open_position"], 1, "99.00", "100.50", "1.50", "risk",
                         t=std_open("E1", D1), why="N = 166 from A_0; " + LOSTW),
                std_exec(date=D2, N=None, A=None), std_exec(date=D3, d=-1, N=None, A=None)], W50,
      orders=[o_open(date=D1, ref="100.70"), o_open(date=D2, N=None, ref="100.70"),
              o_open(date=D3, d=-1, N=None, ref="99.30")], cell=CC)
c.run(P4, {}, [lost_day(D1, [DQ], ["open_position"], 1, "99.00", "100.60", "1.60", "risk",
                        t=std_open("P", D1, N=156), why="N = 156 from A_0; " + LOSTW),
               std_paper(D2, N=None, A=None), std_paper(D3, -1, N=None, A=None)], W50, cell=CC)
x.na(NB, "Notebook files have no unpriced session; SPEC 0.3 changes nothing in them.")
x.withhold("The Strategy B file that the row also names is left to the Strategy B fixtures.")
x.ask("`descriptive`, `or_low` and `or_high` when no session is priced before the first unpriced one. "
      "IC-39 takes the figures and the range over that empty set and does not say what is written "
      "(null, zero, or an object of nulls with n = 0). The three fields are left out.")

x = Fx("A-51", "A-38 and A-40 on the paper files")
for nm, note, data in C38:
    run38(x.case(nm, note + " " + PRIOR, data), nm, True)
for nm, note, gaps, halts in C40:
    run40(x.case(nm, note + " " + PRIOR, inp([F, day("long", B1558, omit=["15:59"])], gaps=gaps,
                                             halts=halts)), nm, True)
x.na(XX + NB, "The outputs of these files for the same inputs are in A-38 and A-40.")

# ========================================================================== A-52
x = Fx("A-52", "Share count of zero or less, equity known")
NZ = "no_order_zero_size"
c = x.case("(a) both terms below one share", "Standard long day with a starting capital of 20. "
           + PRIOR, inp([F, L]))
SM = {"test": {"A_0": "20"}}
c.run(P4, SM, [zero_day(D2, [NZ], 1, "99.00", "100.60", "1.60", "risk", A="20",
                        why="risk term 0.2/1.60 = 0.125, cap term 80/100.60 = 0.795: N = 0")],
      "No order; a zero, recorded; the equity stays known.")
c.run(NB, SM, [nb_flat(D2, 1, "floor(min(0.125, 0.795)) = 0 shares: the day is flat", A=20.0,
                       ratio=abs(99.00 / 100.60 - 1))], "SPEC 1.3 and 0.3: a zero count is a flat day.")
c.run(XX, X(test={"A_0": "20"}),
      [zero_day(D2, [NZ], 1, "99.00", "100.50", "1.50", "risk", A="20",
                why="risk term 0.2/1.50 = 0.133, cap term 80/100.50 = 0.796 (26.6/100.50 = 0.265 for "
                    "TQQQ): N = 0")], "No order; a zero, recorded.", orders=[])
c = x.case("(a) risk term alone below one share", "The day of A-49 (d) with A = 25000 known. "
           + PRIOR, inp([F, HIGH]))
c.run(P4, {}, [zero_day(D2, [NZ], 1, "700.00", "1005.00", "305.00", "risk",
                        why="250/305 = 0.82; the cap term is 99.5: N = 0")],
      "Contrast A-49 (d), where the equity is unknown.")
c.run(XX, X(), [zero_day(D2, [NZ], 1, "700.00", "1005.00", "305.00", "risk",
                         why="250/305 = 0.82; the cap term is 99.5 (33.1 for TQQQ): N = 0")],
      "Contrast A-49 (d), where the equity is unknown.", orders=[])
c.run(NB, {}, [nb_flat(D2, 1, "floor(0.82) = 0 shares", ratio=abs(700.0 / 1005.0 - 1))], "As coded.")


def no_size(date, d, A, paper, why):
    z = zero_day(date, [NZ], d, SIDE[d]["stop"], STD["P", d][0] if paper else SIDE[d]["Pref"],
                 "1.60" if paper else "1.50", None, A=A, why=why)
    del z.sess["size_rule"]
    return z


c = x.case("(b) equity of zero", "Standard long day with a starting capital of 0. " + PRIOR,
           inp([F, L]))
Z0 = {"A_0": "0"}
c.run(P4, {"test": Z0}, [no_size(D2, 1, "0", True, "both terms are 0: N = 0")],
      "No order; a zero, recorded; `known`.")
c.run(XX, X(test=Z0), [no_size(D2, 1, "0", False, "both terms are 0: N = 0")],
      "No order; a zero, recorded; `known`.", orders=[])
c = x.case("(b) negative equity", "Session 1: a short with a one-cent planned risk, so the cap sets "
           "the size; bar 09:50 opens at 200.00 and the loss exceeds the equity. Sessions 2 and 3: a "
           "long and a short signal.",
           inp([day("tight_short", {"09:50": b("200.00 200.00 199.00 199.50")}), L, S]))
BIG = dict(xbar="09:50", xref="200.00", xtype="stop", ser="gap_open")
p1 = paper_day(D1, -1, "99.91", "99.90", "0.01", 1001, "99.80", BIG["xbar"], BIG["xref"], "stop",
               "gap_open", rule="cap", tflags=["cap_bound"])
pa = D(25000) + p1.net
NEG = "both terms are negative, so N is below zero: no order"
c.run(P4, {}, [p1, no_size(D2, 1, pa, True, NEG), no_size(D3, -1, pa, True, NEG)],
      "A after session 1 = 25000 - 100201.101 = -75201.101. No margin call is modelled; the status "
      "stays `known` and A does not change.")
for sp, n, cap, tot in ((X1, 833, "3.33", "-58414.121"), (X2, 277, "1.11", "-2737.949")):
    e1 = exec_day(D1, "E1", -1, "99.91", "99.90", "0.01", n, "99.89", "99.69", "09:50", "200.00",
                  "stop", "gap_open", rule="cap", tflags=["cap_bound"], caps=(cap,))
    ea = D(25000) + e1.net
    c.run(sp, X(), [e1, no_size(D2, 1, ea, False, NEG), no_size(D3, -1, ea, False, NEG)],
          "A after session 1 = %s." % tot, orders=[o_open(date=D1, d=-1, N=n, ref="99.89")])
x.ask("`size_rule` when A is zero or negative. INTERFACE asks for the term that sets the size once "
      "test 7 of IC-12 is reached. With A = 0 the two terms are equal, and with A < 0 the smaller one "
      "is the other term than at a positive equity, against the statement of SPEC 0.3 that the "
      "smaller term 'is the same at any equity'. The field is left out in case (b).")
x.ask("Notebook files at a zero or negative equity. IC-04 gives floor(min(...)), which is then zero "
      "or negative; no passage says what the notebooks do with a negative count. No output is given "
      "for them in case (b).")

# ========================================================================== A-53
x = Fx("A-53", "A halt that ends before the fill-reference minute")
c = x.case("halt 09:34:58 to 09:35:40", "Bar 09:34 holds prints to 09:34:58, bar 09:35 prints from "
           "09:35:40, and bar 09:36 exists. No minute is missing. " + PRIOR,
           inp([F, L], halts=[(D2, "09:34:58", "09:35:40")]))
c.run(XX, X("E1", delays("2", "8")), [halt_known()],
      "(i) decision_ts = 09:35:10. The notice arrived at 09:35:00 and the halt is in force: no "
      "opening order, although bar 09:36 exists.", orders=[])
c.run(XX, X("E1", delays("2", "43")), [std_exec("E1")],
      "(ii) decision_ts = 09:35:45, after the resumption at 09:35:40. The order is live at 09:35:47 "
      "and priced at O[09:36], the same proxy price as under any other declaration.",
      orders=[o_open("E1", ref="100.70", ts=("09:35:00", "09:35:02", "09:35:45", "09:35:46",
                                             "09:35:47", "09:36:00"))])
c.run(P4, {}, [std_paper()], "A paper file has no halt test (IC-12 test 6 is for -exec files) and no "
      "bar is missing: ordinary trade.")
c.nb("Ordinary output.")

# ========================================================================== A-Q1
x = Fx("A-Q1", "Quote-based exit after an entry fill beyond the stop")
x.na(ALL_A, "Not built: the row applies only if `CM-quote` is built, which needs licensed quote data "
     "(H-04). No bar fixture can state it.")
x.o["not_applicable"] = [{"specs": ALL_A + ALL_B,
                          "reason": x.o["not_applicable"][1]["reason"]}]


# ------------------------------------------------------------------------ write
def main():
    os.makedirs(OUT, exist_ok=True)
    for f in FIXTURES:
        p = os.path.join(OUT, f.o["fixture"] + ".json")
        with open(p, "w", encoding="utf-8") as h:
            json.dump(js(f.o), h, indent=1, ensure_ascii=False)
            h.write("\n")
    print("%d fixture files written to %s" % (len(FIXTURES), OUT))


if __name__ == "__main__":
    main()
