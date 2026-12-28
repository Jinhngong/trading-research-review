#!/usr/bin/env python3
"""Write fixtures/B/B-32.json to B-64.json.

Prototype, provisional configuration; synthetic. No figure here is a research result.

This script declares bars, gap classes, halts and hand-worked expected outputs. It holds
no strategy code: it evaluates no decision, scans for no signal, and chooses no window and
no branch. Which sessions are in a window, what a file does at a decision, which bar prices
an order and which flag a session carries are all written below as literals, read from
specs/. The helpers build bars and do arithmetic on numbers that are handed to them: the
mean of a stated list of moves, the standard deviation of a stated list of closes, a band
from a stated sigma and stated reference prices, a net result from stated prices.

Paper and -exec figures are exact fractions. Code-file figures are IEEE doubles.

    python3 fixtures/build_B2.py
"""
import copy
import json
import math
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import fixture_format as ff            # noqa: E402

getcontext().prec = 60
LABEL = "prototype, provisional configuration; synthetic"
OUT = os.path.join(HERE, "B")

STRATEGY_A = ["A1-paper.touch", "A1-paper.through", "A2-paper.touch", "A2-paper.through",
              "A-nb2025", "A-nb2026", "A1-exec", "A2-exec"]
CODE = ["B1-code-py", "B1-code-matlab", "B2-code-py", "B2-code-matlab"]
PAPER = ["B0-paper", "B1-paper", "B2-paper"]
EXEC = ["B1-exec.text", "B1-exec.code", "B2-exec.text", "B2-exec.code"]


# ---------------------------------------------------------------- numbers and dates

def F(x):
    return x if isinstance(x, Fraction) else Fraction(x)


def js(v):
    """Exact numbers to JSON numbers."""
    if isinstance(v, Fraction):
        return int(v) if v.denominator == 1 else float(v)
    if isinstance(v, Decimal):
        return float(v)
    if isinstance(v, dict):
        return {k: js(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [js(x) for x in v]
    return v


def s(v, n=6):
    """A number for a `why` text."""
    if v is None:
        return "null"
    if isinstance(v, int):
        return str(v)
    t = ("%." + str(n) + "f") % float(v)
    return t.rstrip("0").rstrip(".") if "." in t else t


class Cal(object):
    """n consecutive weekday sessions from 2099-01-05 (a Monday); day numbers from 1."""

    def __init__(self, n, early=None, skip=()):
        early = early or {}
        base = [x[0] for x in ff.calendar("2099-01-05", n, skip=skip)]
        self.rows = [[d, early.get(i + 1, "16:00")] for i, d in enumerate(base)]
        self.n = n

    def __call__(self, k):
        return self.rows[k - 1][0]

    def down(self, *spans):
        """Dates of the stated spans of day numbers, each from high to low."""
        out = []
        for hi, lo in spans:
            out += [self(k) for k in range(hi, lo - 1, -1)]
        return out


def runs_of(*items):
    """('105', ('100.50', 7)) -> a flat list of literals."""
    out = []
    for it in items:
        out += [it[0]] * it[1] if isinstance(it, tuple) else [it]
    return out


def avg(*pairs):
    """Mean of 14 stated moves, given as (move, how many)."""
    assert sum(n for _, n in pairs) == 14, pairs
    return sum((F(m) * n for m, n in pairs), Fraction(0)) / 14


def sd(closes):
    """Sample standard deviation of the simple returns between the stated closes,
    oldest first: 15 closes, 14 returns, divisor 13."""
    assert len(closes) == 15, len(closes)
    r = [F(b) / F(a) - 1 for a, b in zip(closes, closes[1:])]
    m = sum(r) / len(r)
    v = sum((x - m) ** 2 for x in r) / (len(r) - 1)
    return (Decimal(v.numerator) / Decimal(v.denominator)).sqrt()


def vw(*parts):
    """Volume-weighted mean of stated (price, number of bars[, volume of each])."""
    num = den = Fraction(0)
    for p in parts:
        vol = p[2] if len(p) == 3 else 1000
        num += F(p[0]) * p[1] * vol
        den += p[1] * vol
    return num / den


def whole(x):
    """Round a positive figure down, refusing one too close to a whole number to trust."""
    n = int(math.floor(x))
    if isinstance(x, Decimal):         # not exact: it holds a square root
        assert Decimal("0.001") < x - n < Decimal("0.999"), x
    return n


def sh_full(A, oday="100"):
    return whole(F(A) / F(oday))


def sh_vol(A, sdv, oday="100"):
    """A * (0.02 / sd) / Oday, rounded down. For a stated sd whose lever is under the cap."""
    A = F(A)
    lever = Decimal("0.02") / sdv
    assert lever < 1, "this helper is for an uncapped lever: %s" % lever
    return whole(Decimal(A.numerator) / Decimal(A.denominator) * lever / Decimal(str(oday)))


def sh_cap(A, cap, oday="100"):
    return whole(F(A) * F(cap) / F(oday))


# ---------------------------------------------------------------- bars

def dbars(px, vol=1, lo="100.00"):
    """A bar from `lo` up to px at each of the twelve decision bars."""
    return {t: [lo, px, lo, px, vol] for t in
            ("09:59", "10:29", "10:59", "11:29", "11:59", "12:29",
             "12:59", "13:29", "13:59", "14:29", "14:59", "15:29")}


def up_close(px):
    return ["100.00", px, "100.00", px, 1]


FLAT = [["09:30", "15:59", "100.00", 1000]]
TPL = {
    # History days. Open 100; every decision bar closes at 101, a move of exactly 0.01
    # (h24: 102.40, a move of 0.024). The last bar closes at 100.50 (h105: 105.00).
    "h": {"segments": FLAT, "bars": dict(dbars("101.00"), **{"15:59": up_close("100.50")})},
    "h105": {"segments": FLAT, "bars": dict(dbars("101.00"), **{"15:59": up_close("105.00")})},
    "h24": {"segments": FLAT, "bars": dict(dbars("102.40"), **{"15:59": up_close("100.50")})},
    # A session that closed at 13:00: no bar after 12:59, whose close is 101.
    "hE": {"segments": [["09:30", "12:59", "100.00", 1000]],
           "bars": {t: b for t, b in dbars("101.00").items() if t <= "12:59"}},
    # Long day: 100 to 09:58, 103 from 09:59, last close 104. The bars after a decision
    # open away from 103 and have a typical price of exactly 103.
    "L": {"segments": [["09:30", "09:58", "100.00", 1000], ["09:59", "15:59", "103.00", 1000]],
          "bars": {"10:01": ["103.10", "103.10", "102.90", "103.00", 1000],
                   "11:31": ["102.90", "103.10", "102.90", "103.00", 1000],
                   "12:01": ["103.20", "103.20", "102.80", "103.00", 1000],
                   "13:31": ["102.80", "103.20", "102.80", "103.00", 1000],
                   "15:59": ["103.00", "104.00", "103.00", "104.00", 1000]}},
    # Short day, the mirror: 97 from 09:59, last close 96.
    "S": {"segments": [["09:30", "09:58", "100.00", 1000], ["09:59", "15:59", "97.00", 1000]],
          "bars": {"10:01": ["96.90", "97.10", "96.90", "97.00", 1000],
                   "13:31": ["97.20", "97.20", "96.80", "97.00", 1000],
                   "15:59": ["97.00", "97.00", "96.00", "96.00", 1000]}},
    # Long day of a session that closed at 13:00: last close 104 at 12:59.
    "LE": {"segments": [["09:30", "09:58", "100.00", 1000], ["09:59", "12:59", "103.00", 1000]],
           "bars": {"10:01": ["103.10", "103.10", "102.90", "103.00", 1000],
                    "12:59": ["103.00", "104.00", "103.00", "104.00", 1000]}},
    # Afternoon day: 100 to 14:28, 101.65 from 14:29, 102 from 14:59, last close 102.50.
    "T14": {"segments": [["09:30", "14:28", "100.00", 1000], ["14:29", "14:58", "101.65", 1000],
                         ["14:59", "15:59", "102.00", 1000]],
            "bars": {"14:31": ["101.75", "101.75", "101.55", "101.65", 1000],
                     "15:01": ["102.10", "102.10", "101.90", "102.00", 1000],
                     "15:59": ["102.00", "102.50", "102.00", "102.50", 1000]}},
    # Flat until 11:28, 103 from 11:29, last close 104.
    "F12": {"segments": [["09:30", "11:28", "100.00", 1000], ["11:29", "15:59", "103.00", 1000]],
            "bars": {"12:01": ["103.20", "103.20", "102.80", "103.00", 1000],
                     "15:59": ["103.00", "104.00", "103.00", "104.00", 1000]}},
    # 103 from 09:59, 102 from 11:59, 100 from 12:29.
    "V2": {"segments": [["09:30", "09:58", "100.00", 1000], ["09:59", "11:58", "103.00", 1000],
                        ["11:59", "12:28", "102.00", 1000], ["12:29", "15:59", "100.00", 1000]],
           "bars": {"10:01": ["103.10", "103.10", "102.90", "103.00", 1000],
                    "11:31": ["102.90", "103.10", "102.90", "103.00", 1000],
                    "12:01": ["102.20", "102.20", "101.80", "102.00", 1000],
                    "12:31": ["99.90", "100.10", "99.90", "100.00", 1000]}},
    # 103 from 09:59; bar 11:29 closes at 102 (G1a) or at 103 (G1b); 100 from 11:30.
    "G1a": {"segments": [["09:30", "09:58", "100.00", 1000], ["09:59", "11:28", "103.00", 1000],
                         ["11:29", "11:29", "102.00", 1000], ["11:30", "15:59", "100.00", 1000]],
            "bars": {"10:01": ["103.10", "103.10", "102.90", "103.00", 1000],
                     "11:31": ["100.10", "100.10", "99.90", "100.00", 1000]}},
    "G1b": {"segments": [["09:30", "09:58", "100.00", 1000], ["09:59", "11:29", "103.00", 1000],
                         ["11:30", "15:59", "100.00", 1000]],
            "bars": {"10:01": ["103.10", "103.10", "102.90", "103.00", 1000],
                     "11:31": ["100.10", "100.10", "99.90", "100.00", 1000]}},
}
STD18 = runs_of("105", ("100.50", 7), "105", ("100.50", 6))   # closes t-15 .. t-1


def mix(a, b):
    """Two day tables; the entries of b win."""
    out = dict(a)
    out.update(b)
    return out


def inp(cal, days, gaps=(), halts=(), second=None, dividends=()):
    """The compact input. `days` maps a day number (or a date) to a template name, a
    day description, or None for a session without rows."""
    d = {"*": {"use": "h"}}
    for k, v in days.items():
        key = cal(k) if isinstance(k, int) else k
        d[key] = {"use": v} if isinstance(v, str) else copy.deepcopy(v)
    used = sorted({v["use"] for v in d.values() if v and "use" in v})
    out = {"calendar": cal.rows, "templates": {u: TPL[u] for u in used}, "days": d}
    if gaps:
        out["gaps"] = [[cal(k), t, c] for k, t, c in gaps]
    if halts:
        out["halts"] = [{"date": cal(k), "start": a, "end": b} for k, a, b in halts]
    if second:
        adj, proof, rows = second
        out["second"] = {"adjusted": adj, "convention_proof": proof,
                         "days": {cal(k): {"bars": b} for k, b in rows.items()}}
    if dividends:
        out["dividends"] = [{"ex_date": cal(k), "amount": a} for k, a in dividends]
    return out


# ---------------------------------------------------------------- groups of spec files

class G(object):
    """Files that share one expected output."""

    def __init__(self, *specs):
        self.specs = list(specs)
        self.exec = "-exec" in specs[0]
        self.b0 = specs[0].startswith("B0")
        self.b2 = specs[0].startswith("B2")
        self.sx = ["scheduled_exit_approx"] if self.exec else []
        self.name = "/".join(specs)


P0, P1, P2 = G("B0-paper"), G("B1-paper"), G("B2-paper")
X1, X2 = G("B1-exec.text", "B1-exec.code"), G("B2-exec.text", "B2-exec.code")
X1T, X1C, X2T, X2C = (G(x) for x in EXEC)
ALL = [P0, P1, P2, X1, X2]
B2S = [P2, X2]
B01 = [P0, P1, X1]

DELAYS = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}


def run(g, cal, first, last, ov=None, margin="M-1x", hist=None):
    r = {"first": cal(first), "last": cal(last)}
    if hist:
        r["history_start"] = cal(hist)
    if ov:
        r["overrides"] = dict(ov)
    if g.exec:
        r.update({"entry_level": "E1", "delays": DELAYS, "lambda_stop": None,
                  "cost": {"scenario": "S1"}, "margin": {"scenario": margin}})
    return r


def R(g, r, expect, why):
    return {"specs": list(g.specs), "run": r,
            "expect": js(expect), "why": why}


# ---------------------------------------------------------------- expected records

PC_STD = ("last_bar", "100.50", "100.50")
PC_NONE = ("undefined", None, None)
A0 = Fraction(100000)


def ses(g, status, A, net, flags, ctx=(), eq="known", oday="100", pc=PC_STD, vol=None):
    """A session record. `vol` is (status, sd, dates) for a B2 file."""
    A = None if A is None else F(A)
    net = None if net is None else F(net)
    e = {"status": status, "equity_status": eq, "A": A, "net": net,
         "ret": None if net is None else (Fraction(0) if net == 0 else net / A),
         "flags": sorted(flags), "unpriced_context": sorted(ctx or ()),
         "Oday": None if oday is None else F(oday)}
    if pc is not None:
        e.update({"pc_status": pc[0], "PC_raw": None if pc[1] is None else F(pc[1]),
                  "PC": None if pc[2] is None else F(pc[2])})
    if not g.b2:
        e.update({"vol_window_status": None, "sigma_d": None, "vol_dates": None})
    elif vol is not None:
        e["vol_window_status"] = vol[0]
        if len(vol) == 3:
            e.update({"sigma_d": vol[1], "vol_dates": vol[2]})
    return e


def brief(status, flags, ctx=(), eq="known", net="skip", **more):
    e = {"status": status, "equity_status": eq, "flags": sorted(flags),
         "unpriced_context": sorted(ctx)}
    if net != "skip":
        e.update({"net": net, "ret": net})
    e.update(more)
    return e


SAME, NEXT = "idealised:same_print_as_decision", "next_bar_open_proxy"
SCHED, COND = "scheduled_close", "conditional_bar_scenario"


def trade(g, date, side, shares, ebar, eref, xbar=None, xref=None, xtype=None, flags=(),
          xclass=None):
    """A trade from stated bars and reference prices. Paper: $0.001 a share against each
    order and $0.0035 a share commission. -exec: S1, one cent and $0.0035."""
    slip, comm = F("0.01") if g.exec else F("0.001"), F("0.0035")
    ep = F(eref) + side * slip
    t = {"date": date, "side": side, "shares": shares, "entry_bar": ebar, "entry_ref": F(eref),
         "entry_price": ep, "entry_class": NEXT if g.exec else SAME}
    if xbar is None:
        t.update({"exit_bar": None, "exit_ref": None, "exit_price": None, "exit_class": None,
                  "exit_type": None, "result_per_share": None, "net": None})
    else:
        xp = F(xref) - side * slip
        res = side * (xp - ep) - 2 * comm
        cls = xclass or (SAME if not g.exec else SCHED if xtype == "scheduled" else NEXT)
        t.update({"exit_bar": xbar, "exit_ref": F(xref), "exit_price": xp, "exit_class": cls,
                  "exit_type": xtype, "result_per_share": res,
                  "net": None if shares is None else shares * res})
    t["flags"] = sorted(flags)
    return t


def tw(t):
    """The arithmetic of one trade, for a `why` text."""
    if t["exit_bar"] is None:
        return "entry %s, no exit" % s(t["entry_price"])
    a = "%s: in %s, out %s, less 0.007 = %s a share" % (
        "long" if t["side"] == 1 else "short", s(t["entry_price"]), s(t["exit_price"]),
        s(t["result_per_share"]))
    if t["shares"] is None:
        return a + "; no share count"
    return a + "; x %d = %s" % (t["shares"], s(t["net"]))


def dec(g, p, sig, hi, lo, vwap, status, win, passed, pos, act, flags=()):
    """A decision with a band. hi and lo are the stated reference prices, max and min of
    Oday and PC."""
    return {"p": F(p), "sigma": sig, "UB": F(hi) * (1 + sig), "LB": F(lo) * (1 - sig),
            "vwap": None if g.b0 else vwap, "band_window_status": status, "window_dates": win,
            "passed_over": passed, "position_before": pos, "action": act, "flags": sorted(flags)}


def dec_none(g, p, vwap, pos, act, flags):
    """A decision whose band a market fact leaves undefined (W-strict)."""
    return {"p": F(p), "sigma": None, "UB": None, "LB": None, "vwap": None if g.b0 else vwap,
            "band_window_status": "undefined_market_fact", "window_dates": None,
            "passed_over": None, "position_before": pos, "action": act, "flags": sorted(flags)}


def dec_unres(pos, status="unresolved"):
    """The decision at which modelling stops."""
    e = {"p": None, "sigma": None, "UB": None, "LB": None, "vwap": None,
         "position_before": pos, "action": "unresolved"}
    if status:
        e.update({"band_window_status": status, "window_dates": None, "passed_over": None})
    return e


def cell(cls, n, priced, unpriced, warm=0, own=(), eq_only=(), eq_from=None, rec=()):
    e = {"class": cls, "n_sessions": n, "n_priced": priced, "n_unpriced": unpriced,
         "n_warmup": warm, "unpriced_own": list(own), "unpriced_equity_only": list(eq_only),
         "equity_unknown_from": eq_from, "recovered": list(rec)}
    if cls == "incomplete":
        e["headline"] = None
    return e


ONE = cell("complete", 1, 1, 0)

# Bars at 103 (or 97) up to each decision of the L and S days; 29 bars at 100 before them.
N_AFTER = {"10:00": 1, "10:30": 31, "11:00": 61, "11:30": 91, "12:00": 121, "12:30": 151,
           "13:00": 181, "13:30": 211, "14:00": 241, "14:30": 271, "15:00": 301, "15:30": 331}


def vL(tau):
    return vw(("100", 29), ("103", N_AFTER[tau]))


def vS(tau):
    return vw(("100", 29), ("97", N_AFTER[tau]))


V14 = {"14:00": F("100"), "14:30": vw(("100", 299), ("101.65", 1)),
       "15:00": vw(("100", 299), ("101.65", 30), ("102", 1)),
       "15:30": vw(("100", 299), ("101.65", 30), ("102", 31))}

S01 = avg(("0.01", 14))
HI, LO = "100.50", "100"          # max and min of Oday 100 and PC 100.50


def L_trade(g, date, sh):
    """10:00 decision to the final exit of an L day."""
    if g.exec:
        return trade(g, date, 1, sh, "10:01", "103.10", "15:59", "104", "scheduled", g.sx)
    return trade(g, date, 1, sh, "09:59", "103", "15:59", "104", "scheduled")


def S_trade(g, date, sh):
    if g.exec:
        return trade(g, date, -1, sh, "10:01", "96.90", "15:59", "96", "scheduled", g.sx)
    return trade(g, date, -1, sh, "09:59", "97", "15:59", "96", "scheduled")


def L_open(g, date, sh):
    """The entry of an L day, still open when modelling stops."""
    return trade(g, date, 1, sh, *(("10:01", "103.10") if g.exec else ("09:59", "103")))


def S_open(g, date, sh):
    return trade(g, date, -1, sh, *(("10:01", "96.90") if g.exec else ("09:59", "97")))


def T14_trade(g, date, sh):
    """14:30 decision to the final exit of a T14 day."""
    if g.exec:
        return trade(g, date, 1, sh, "14:31", "101.75", "15:59", "102.50", "scheduled", g.sx)
    return trade(g, date, 1, sh, "14:29", "101.65", "15:59", "102.50", "scheduled")


def T15_trade(g, date, sh):
    """15:00 decision to the final exit of a T14 day."""
    if g.exec:
        return trade(g, date, 1, sh, "15:01", "102.10", "15:59", "102.50", "scheduled", g.sx)
    return trade(g, date, 1, sh, "14:59", "102", "15:59", "102.50", "scheduled")


def shares(g, A, sdv):
    """floor(A/100), or floor(A x 0.02/sd / 100) for a B2 file, the lever being under 1."""
    return sh_vol(A, sdv) if g.b2 else sh_full(A)


def size_why(g, A, sdv, n):
    if g.b2:
        return "sd %s, lever 0.02/sd = %s (below every cap): floor(%s x lever / 100) = %d" % (
            s(sdv, 9), s(Decimal("0.02") / sdv, 6), s(F(A)), n)
    return "floor(%s / 100) = %d" % (s(F(A)), n)


# ---------------------------------------------------------------- files

FIX = {}


def fixture(name, title, cases, na=(), withheld=(), questions=()):
    na = [{"specs": STRATEGY_A, "reason": "Strategy A file: it reads none of the inputs of "
           "this row."}] + [{"specs": a, "reason": b} for a, b in na]
    FIX[name] = {"fixture": name, "title": title, "label": LABEL, "cases": cases,
                 "not_applicable": na, "withheld": list(withheld),
                 "spec_questions": list(questions)}


def case(name, note, data, rs):
    return {"case": name, "note": note, "input": data, "runs": rs}


NO_WINDOW_RULE = ("A code file has no window_rule and no gap classes: it takes the next older "
                  "row for the minute. What it does with an absent row, and the status of its "
                  "inputs, is B-41.")
NO_EQUITY_RULE = ("SPEC 0.3 is not applied to a code file's own arithmetic. Its equity and "
                  "the labels of its reconciliation table are B-55 and B-58 to B-62.")


def dump(o, ind=0):
    """JSON with short objects and lists on one line."""
    flat = json.dumps(o, ensure_ascii=False)
    if len(flat) + ind <= 150 or not isinstance(o, (dict, list)):
        return flat
    pad = " " * (ind + 1)
    if isinstance(o, dict):
        body = ",\n".join("%s%s: %s" % (pad, json.dumps(k, ensure_ascii=False),
                                        dump(v, ind + 1)) for k, v in o.items())
        return "{\n%s\n%s}" % (body, " " * ind)
    if all(not isinstance(x, (dict, list)) for x in o):
        lines, cur = [], ""
        for x in o:
            t = json.dumps(x, ensure_ascii=False)
            if cur and len(cur) + len(t) + ind > 146:
                lines.append(cur)
                cur = ""
            cur += (", " if cur else "") + t
        lines.append(cur)
        return "[\n%s\n%s]" % (",\n".join(pad + x for x in lines), " " * ind)
    return "[\n%s\n%s]" % (",\n".join(pad + dump(x, ind + 1) for x in o), " " * ind)


# ================================================================ B-32

def b32():
    cases = []
    causes = {
        "a": ("session t-3 closed at 13:00", "absent_calendar", {15: "13:00"}, "hE", (), (),
              "101"),
        "b": ("bar 14:29 of t-3 is missing with G-halt", "absent_halt", {},
              {"use": "h", "omit": ["14:29"]}, [(15, "14:29", "G-halt")],
              [(15, "14:29:00", "14:30:00")], "100.50"),
        "c": ("bar 14:29 of t-3 is missing with G-notrade", "absent_notrade", {},
              {"use": "h", "omit": ["14:29"]}, [(15, "14:29", "G-notrade")], (), "100.50"),
    }
    variants = {
        # name: close of 14:29 in t-15, close of 14:29 in t-16, stated move of t-15
        "": ("102.40", "101.00", "0.024"),
        "-changed-t-15": ("103.80", "101.00", "0.038"),
        "-changed-t-16": ("102.40", "109.00", "0.024"),
    }
    for key, (what, st, early, day15, gaps, halts, dc15) in causes.items():
        for vn, (c3, c2, mv3) in variants.items():
            cal = Cal(18, early)
            data = inp(cal, {2: {"use": "h", "bars": {"14:29": up_close(c2)}},
                             3: {"use": "h105", "bars": {"14:29": up_close(c3)}},
                             11: "h105", 15: day15, 18: "T14"}, gaps, halts)
            sig = avg(("0.01", 13), (mv3, 1))
            closes = runs_of("105", ("100.50", 7), "105", ("100.50", 3), dc15, ("100.50", 2))
            sdv = sd(closes)
            win, passed = cal.down((17, 16), (14, 3)), [[cal(15), st]]
            opens_1430 = vn != "-changed-t-15"      # 101.65 against 101.6055 or 101.706
            rs = []
            for g in ALL:
                sh = shares(g, A0, sdv)
                t = (T14_trade if opens_1430 else T15_trade)(g, cal(18), sh)
                d1430 = dec(g, "101.65", sig, HI, LO, V14["14:30"], "substituted", win, passed,
                            0, "open_long" if opens_1430 else "none")
                d1500 = dec(g, "102", S01, HI, LO, V14["15:00"],
                            "substituted" if key == "a" else "complete",
                            win if key == "a" else cal.down((17, 4)),
                            passed if key == "a" else [], 1 if opens_1430 else 0,
                            "none" if opens_1430 else "open_long")
                rs.append(R(g, run(g, cal, 18, 18), {
                    "status": "completed",
                    "sessions": {cal(18): ses(g, "priced", A0, t["net"], g.sx, vol=(
                        "complete", sdv, cal.down((17, 3))))},
                    "trades": [t], "decisions": {cal(18): {"14:30": d1430, "15:00": d1500}},
                    "cell": ONE},
                    "t = %s. At 14:30 the scan takes t-1, t-2, passes t-3 (%s), takes t-4 to "
                    "t-15. sigma = (13 x 0.01 + %s)/14 = %s; UB = 100.50 x (1 + sigma) = %s; "
                    "p = 101.65, so the long opens at %s. At 15:00 sigma = 0.01, UB = 101.505, "
                    "p = 102. %s. %s." % (
                        cal(18), st, mv3, s(sig), s(F(HI) * (1 + sig)),
                        "14:30" if opens_1430 else "15:00 and not at 14:30",
                        size_why(g, A0, sdv, sh), tw(t))))
            extra = {"": "", "-changed-t-15": " Bar 14:29 of t-15 closes at 103.80 instead of "
                     "102.40: sigma changes, and with it the decision.",
                     "-changed-t-16": " Bar 14:29 of t-16 closes at 109.00 instead of 101.00: "
                     "nothing changes."}[vn]
            cases.append(case(key + vn, "W-substitute. t is day 18; %s (day 15).%s" % (
                what, extra), data, rs))
    fixture("B-32", "W-substitute: a window session has no value at the minute because of a "
            "market fact", cases, [(CODE, NO_WINDOW_RULE)])


# ================================================================ B-33

LATE = {3: "h105", 11: "h105", 21: "h105", 25: "h105"}      # last closes at 105


def b33_data(cal, day15, gaps, second=None, t="L", day30="L", halts=(), extra=None):
    days = dict(LATE)
    days.update({15: day15, 18: t, 30: day30})
    days.update(extra or {})
    return inp(cal, days, gaps, halts, second)


def unresolved_single(cal, sdv, why, tau, pos, mk_trade):
    """Runs on t alone, in which the band window is unresolved at decision tau."""
    rs = []
    for g in ALL:
        sh = shares(g, A0, sdv)
        ts = [mk_trade(g, cal(18), sh)] if mk_trade else []
        ds = {tau: dec_unres(pos)}
        if tau != "10:00" and mk_trade:
            ds["10:00"] = dec(g, "103", S01, HI, LO, vL("10:00"), "complete",
                              cal.down((17, 4)), [], 0, "open_long")
        rs.append(R(g, run(g, cal, 18, 18), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "unpriced", A0, None, ["data_quality_unresolved"],
                                      ["band_window"],
                                      vol=("complete", sdv, cal.down((17, 3))))},
            "trades": ts, "decisions": {cal(18): dict(sorted(ds.items()))},
            "cell": cell("incomplete", 1, 0, 1, own=[cal(18)])},
            why + (" The position opened at 10:00 is listed with its entry and no exit (IC-37). "
                   + size_why(g, A0, sdv, sh) if mk_trade else " No position had been opened.")))
    return rs


def fourteen_after(cal, tau, closes30, sig30, t_opens):
    """One compounding run over s+1 to s+15, s being day 15, and a clean run on s+15."""
    rs, sd30 = [], sd(closes30)
    for g in ALL:
        exp = {cal(16): brief("unpriced", ["data_quality_unresolved"], ["band_window"], net=None,
                              A=100000)}
        for k in range(17, 30):
            exp[cal(k)] = brief("unpriced", ["data_quality_unresolved", "equity_unknown"],
                                ["band_window"], "unknown", net=None, A=None)
        exp[cal(30)] = ses(g, "unpriced", None, None, ["equity_unknown"] + g.sx, (), "unknown",
                           vol=("complete", sd30, cal.down((29, 15))))
        win = cal.down((29, 16))
        d30 = {"10:00": dec(g, "103", sig30, HI, LO, vL("10:00"), "complete", win, [], 0,
                            "open_long"),
               "14:30": dec(g, "103", sig30, HI, LO, vL("14:30"), "complete", win, [], 1,
                            "none")}
        dd = {cal(k): {tau: dec_unres(0)} for k in (16, 22, 29)}
        dd[cal(30)] = d30
        trades = ([L_open(g, cal(18), None)] if t_opens else []) + [L_trade(g, cal(30), None)]
        rs.append(R(g, run(g, cal, 16, 30), {
            "status": "completed", "sessions": exp, "trades": trades, "decisions": dd,
            "cell": cell("incomplete", 15, 0, 15, own=[cal(k) for k in range(16, 30)],
                         eq_only=[cal(30)], eq_from=cal(17))},
            "The unknown observation is in s = t-3 = day 15. The windows of s+1 to s+14 (days 16 "
            "to 29) hold it and each is unresolved at %s; the window of s+15 (day 30) is days 29 "
            "to 16 and is complete. Day 16 reads A_0; from day 17 on equity is unknown, so day "
            "30 is unpriced for that reason alone (SPEC 0.3 rule 4): its decisions, prices and "
            "result per share are formed and its share count is not. sigma on day 30 = %s." % (
                tau, s(sig30))))
        sh = shares(g, A0, sd30)
        t = L_trade(g, cal(30), sh)
        rs.append(R(g, run(g, cal, 30, 30), {
            "status": "completed",
            "sessions": {cal(30): ses(g, "priced", A0, t["net"], g.sx,
                                      vol=("complete", sd30, cal.down((29, 15))))},
            "trades": [t], "decisions": {cal(30): d30}, "cell": ONE},
            "The same day 30 as the first session of a run: the band window is complete and the "
            "session is priced. %s. %s." % (size_why(g, A0, sd30, sh), tw(t))))
    return rs


# Closes of days 15 to 29 when day 18 is an L day.
C30_L = runs_of(("100.50", 3), "104", ("100.50", 2), "105", ("100.50", 3), "105", ("100.50", 4))
SIG30_L = avg(("0.01", 13), ("0.03", 1))


def b33():
    cal, sdv, cases = Cal(30), sd(STD18), []
    miss = {"use": "h", "omit": ["14:29"]}
    kinds = [
        ("g-data", "bar 14:29 of t-3 is missing with G-data", miss, [(15, "14:29", "G-data")]),
        ("no-class", "bar 14:29 of t-3 is missing and no class is supplied", miss, []),
        ("close-outside-range", "bar 14:29 of t-3 exists and its close, 102.40, lies above its "
         "high, 101.00", {"use": "h", "bars": {"14:29": ["100.00", "101.00", "100.00", "102.40",
                                                         1]}}, []),
        ("close-zero", "bar 14:29 of t-3 exists and its close is zero",
         {"use": "h", "bars": {"14:29": ["100.00", "101.00", "0.00", "0.00", 1]}}, []),
    ]
    for name, what, day, gaps in kinds:
        rs = unresolved_single(
            cal, sdv, "At 14:30 the scan takes t-1, t-2 and stops at t-3, whose observation is "
            "unknown. No older session is used.", "14:30", 1, L_open)
        if name in ("g-data", "no-class"):
            rs += fourteen_after(cal, "14:30", C30_L, SIG30_L, True)
        cases.append(case(name, "W-substitute. t is day 18; %s (day 15)." % what,
                          b33_data(cal, day, gaps), rs))
    rs = unresolved_single(
        cal, sdv, "Bar 09:30 of t-3 is missing with G-data, so none of its twelve observations "
        "can be formed. The first decision, 10:00, is already unresolved and modelling stops "
        "there: no later decision has a record.", "10:00", 0, None)
    # Day 18 opens nothing here: its own 10:00 decision is unresolved.
    rs += fourteen_after(cal, "10:00", C30_L, SIG30_L, False)
    cases.append(case("bar-0930", "W-substitute. t is day 18; bar 09:30 of t-3 (day 15) is "
                      "missing with G-data.",
                      b33_data(cal, {"use": "h", "omit": ["09:30"]}, [(15, "09:30", "G-data")]),
                      rs))
    fixture("B-33", "W-substitute: a window observation is unknown", cases,
            [(CODE, NO_WINDOW_RULE)],
            questions=["The row says that with bar 09:30 missing 'all twelve decisions are "
                       "unresolved'. INTERFACE 3.3 records no decision after modelling has "
                       "stopped, so an output can show the first (10:00) only. The other eleven "
                       "are not asserted. No conflict in the result."])


# ================================================================ B-34

def b34():
    cal, cases = Cal(18), []
    sdv = sd(STD18)
    miss = {"use": "h", "omit": ["14:29"]}
    old = {"use": "h105", "bars": {"14:29": up_close("109.00")}}      # t-15: must not be read
    base = {3: old, 11: "h105", 18: "T14"}
    sec = {15: {"14:29": up_close("102.40")}}

    data = inp(cal, mix(base, {15: miss}), [(15, "14:29", "G-data")], (), (False, True, sec))
    sig, rs = avg(("0.01", 13), ("0.024", 1)), []
    win = cal.down((17, 4))
    for g in ALL:
        sh = shares(g, A0, sdv)
        t = T14_trade(g, cal(18), sh)
        rs.append(R(g, run(g, cal, 18, 18), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, t["net"],
                                      ["recovered_second_source"] + g.sx,
                                      vol=("complete", sdv, cal.down((17, 3))))},
            "trades": [t],
            "decisions": {cal(18): {"14:30": dec(g, "101.65", sig, HI, LO, V14["14:30"],
                                                 "complete", win, [], 0, "open_long")}},
            "cell": cell("complete_recovered", 1, 1, 0, rec=[cal(18)])},
            "The bar of t-3 is recovered with a close of 102.40, a move of 0.024, and takes its "
            "slot: t-1 to t-14, nothing passed over. sigma = (13 x 0.01 + 0.024)/14 = 0.011, UB "
            "= 101.6055, p = 101.65: long. Bar 14:29 of t-15 closes at 109 and would show if it "
            "were read. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
    cases.append(case("bar-1429-unadjusted", "t is day 18; bar 14:29 of t-3 (day 15) is missing "
                      "with G-data and present in an unadjusted second source with a convention "
                      "proof.", data, rs))

    data = inp(cal, {3: "h105", 11: "h105", 18: "L", 15: {"use": "h", "omit": ["09:30"]}},
               [(15, "09:30", "G-data")], (),
               (False, True, {15: {"09:30": ["101.50", "101.50", "100.00", "100.00", 1000]}}))
    m15 = 1 - F("101") / F("101.50")
    sig0, rs = (13 * F("0.01") + m15) / 14, []
    for g in ALL:
        sh = shares(g, A0, sdv)
        t = L_trade(g, cal(18), sh)
        rs.append(R(g, run(g, cal, 18, 18), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, t["net"],
                                      ["recovered_second_source"] + g.sx,
                                      vol=("complete", sdv, cal.down((17, 3))))},
            "trades": [t],
            "decisions": {cal(18): {
                "10:00": dec(g, "103", sig0, HI, LO, vL("10:00"), "complete", win, [], 0,
                             "open_long"),
                "14:30": dec(g, "103", sig0, HI, LO, vL("14:30"), "complete", win, [], 1,
                             "none")}},
            "cell": cell("complete_recovered", 1, 1, 0, rec=[cal(18)])},
            "The recovered bar 09:30 of t-3 opens at 101.50, so each move of t-3 is |101/101.50 "
            "- 1| = %s and sigma = %s at every decision. %s. %s." % (
                s(m15, 8), s(sig0, 8), size_why(g, A0, sdv, sh), tw(t))))
    cases.append(case("bar-0930-unadjusted", "t is day 18; bar 09:30 of t-3 (day 15) is missing "
                      "with G-data and present in an unadjusted second source with a convention "
                      "proof.", data, rs))

    for name, second, what in (
            ("adjusted-only", (True, True, sec), "an adjusted series"),
            ("no-convention-proof", (False, False, sec), "an unadjusted series without a "
             "convention proof")):
        data = inp(cal, mix(base, {15: miss}), [(15, "14:29", "G-data")], (), second)
        rs = unresolved_single(
            cal, sdv, "The second source is not used: it is %s. The observation of t-3 stays "
            "unknown at 14:30, as in B-33." % what, "14:30", 0, None)
        cases.append(case(name, "t is day 18; as the first case, but the second source holds "
                          "the bar in %s." % what, data, rs))
    data = inp(cal, {3: "h105", 11: "h105", 18: "L", 15: {"use": "h", "omit": ["09:30"]}},
               [(15, "09:30", "G-data")], (),
               (True, True, {15: {"09:30": ["101.50", "101.50", "100.00", "100.00", 1000]}}))
    cases.append(case("bar-0930-adjusted-only", "t is day 18; bar 09:30 of t-3 (day 15), held "
                      "by the second source as an adjusted series only.", data,
                      unresolved_single(cal, sdv, "The adjusted series is not used. Bar 09:30 "
                                        "of t-3 stays missing and the first decision is "
                                        "unresolved, as in B-33.", "10:00", 0, None)))
    fixture("B-34", "W-substitute: the missing window bar is present in the second source", cases,
            [(CODE, "The row states the window status of paper and -exec files. A code file "
              "reads a recovered bar as a row (IC-09) and has no window_rule.")])


# ================================================================ B-35 and B-36

STRICT = {"window_rule": "W-strict"}
BUMF = "band_undefined_market_fact"


def strict_fourteen(cal, day15_close, key):
    """W-strict over s+1 to s+15 with a market-fact absence in s = day 15; t (day 18) is a
    T14 day. key 'a': early close (13:30 to 15:30 undefined); else 14:30 only."""
    # Day 18 moves: 0 up to 14:00, 0.0165 at 14:29, 0.02 from 14:59.
    sig30 = {"10:00": avg(("0.01", 13), ("0", 1)), "14:30": avg(("0.01", 13), ("0.0165", 1))}
    c18 = "102.50"
    closes30 = runs_of(day15_close, ("100.50", 2), c18, ("100.50", 2), "105", ("100.50", 3),
                       "105", ("100.50", 4))
    sd30, rs = sd(closes30), []
    for g in ALL:
        sdt = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 3), day15_close,
                         ("100.50", 2)))
        trades, A = [], A0
        exp = {cal(k): brief("priced", [BUMF], net=0, A=100000) for k in (16, 17)}
        if key == "a":
            exp[cal(18)] = brief("priced", [BUMF], net=0, A=100000)
        else:
            t = T15_trade(g, cal(18), shares(g, A0, sdt))
            trades.append(t)
            exp[cal(18)] = brief("priced", [BUMF] + g.sx, net=t["net"], A=A0)
            exp[cal(18)]["ret"] = t["net"] / A0
            A = A0 + t["net"]
        for k in range(19, 30):
            exp[cal(k)] = brief("priced", [BUMF], net=0, A=A)
        sh = shares(g, A, sd30)
        t30 = L_trade(g, cal(30), sh)
        exp[cal(30)] = ses(g, "priced", A, t30["net"], g.sx,
                           vol=("complete", sd30, cal.down((29, 15))))
        dd = {cal(k): {"14:30": dec_none(g, "101", None, 0, "none", [BUMF])} for k in
              (16, 22, 29)}
        for v in dd.values():
            v["14:30"].pop("vwap")
        win = cal.down((29, 16))
        dd[cal(30)] = {tau: dec(g, "103", sig30[tau], HI, LO, vL(tau), "complete", win, [], pos,
                                act) for tau, pos, act in
                       (("10:00", 0, "open_long"), ("14:30", 1, "none"))}
        rs.append(R(g, run(g, cal, 16, 30, STRICT), {
            "status": "completed", "sessions": exp, "trades": trades + [t30], "decisions": dd,
            "cell": cell("complete", 15, 15, 0)},
            "Sessions s+1 to s+14 (days 16 to 29) have s = day 15 among their 14 sessions: the "
            "band is undefined at 14:30 in each and each is priced. Days without a signal are "
            "zeros. The window of s+15 (day 30) is days 29 to 16: complete. %s Day 30: %s. %s." % (
                "" if key == "a" else "Day 18 opens at 15:00: %s." % tw(trades[0]),
                size_why(g, A, sd30, sh), tw(t30))))
    return rs


def b35():
    cases = []
    for key, what, early, day15, gaps, halts, dc in (
            ("a", "session t-3 closed at 13:00", {15: "13:00"}, "hE", (), (), "101"),
            ("b", "bar 14:29 of t-3 is missing with G-halt", {},
             {"use": "h", "omit": ["14:29"]}, [(15, "14:29", "G-halt")],
             [(15, "14:29:00", "14:30:00")], "100.50"),
            ("c", "bar 14:29 of t-3 is missing with G-notrade", {},
             {"use": "h", "omit": ["14:29"]}, [(15, "14:29", "G-notrade")], (), "100.50")):
        cal = Cal(30, early)
        data = b33_data(cal, day15, gaps, t="T14", halts=halts)
        sdv, rs = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 3), dc, ("100.50", 2))), []
        for g in ALL:
            vol = ("complete", sdv, cal.down((17, 3)))
            d = {"14:30": dec_none(g, "101.65", V14["14:30"], 0, "none", [BUMF])}
            if key == "a":
                d["15:00"] = dec_none(g, "102", V14["15:00"], 0, "none", [BUMF])
                d["15:30"] = dec_none(g, "102", V14["15:30"], 0, "none", [BUMF])
                exp = {"status": "completed",
                       "sessions": {cal(18): ses(g, "priced", A0, 0, [BUMF], vol=vol)},
                       "trades": [], "decisions": {cal(18): d}, "cell": ONE}
                why = ("The 14 sessions before t include t-3, which has no bar at or after "
                       "13:00: the band is undefined at 13:30 to 15:30. Prices are inside the "
                       "band until 14:00 and no entry can be evaluated after it. No trade; a "
                       "priced zero.")
            else:
                sh = shares(g, A0, sdv)
                t = T15_trade(g, cal(18), sh)
                d["15:00"] = dec(g, "102", S01, HI, LO, V14["15:00"], "complete",
                                 cal.down((17, 4)), [], 0, "open_long")
                exp = {"status": "completed",
                       "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF] + g.sx,
                                                 vol=vol)},
                       "trades": [t], "decisions": {cal(18): d}, "cell": ONE}
                why = ("At 14:30 t-3 has no observation: the band is undefined and nothing is "
                       "opened, although p = 101.65 stands above 100.50 x 1.01 = 101.505, the "
                       "level the other 13 would give. At 15:00 all 14 are values: sigma 0.01, "
                       "p = 102 > 101.505, long. %s. %s." % (size_why(g, A0, sdv, sh), tw(t)))
            rs.append(R(g, run(g, cal, 18, 18, STRICT), exp, why))
        rs += strict_fourteen(cal, dc, key)
        cases.append(case(key, "W-strict. t is day 18; %s (day 15)." % what, data, rs))
    fixture("B-35", "W-strict: the market-fact cases of B-32", cases, [(CODE, NO_WINDOW_RULE)])


def b36():
    cases = []
    miss, gap = {"use": "h", "omit": ["14:29"]}, [(15, "14:29", "G-data")]
    # (a)
    cal = Cal(30)
    rs = []
    for g in ALL:
        sdv = sd(STD18)
        sh = shares(g, A0, sdv)
        rs.append(R(g, run(g, cal, 18, 18, STRICT), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "unpriced", A0, None, ["data_quality_unresolved"],
                                      ["band_window"],
                                      vol=("complete", sdv, cal.down((17, 3))))},
            "trades": [L_open(g, cal(18), sh)],
            "decisions": {cal(18): {"14:30": dec_unres(1)}},
            "cell": cell("incomplete", 1, 0, 1, own=[cal(18)])},
            "Thirteen of the 14 sessions are values and t-3 is unknown at 14:30: unresolved. "
            "The long of the 10:00 decision is listed without an exit. " +
            size_why(g, A0, sdv, sh)))
    multi = fourteen_after(cal, "14:30", C30_L, SIG30_L, True)
    for r in multi:
        r["run"]["overrides"] = dict(STRICT)
    cases.append(case("a", "W-strict. t is day 18; bar 14:29 of t-3 (day 15) is missing with "
                      "G-data; every other observation is a value.",
                      b33_data(cal, miss, gap), rs + multi))
    # (b)
    cal = Cal(18, {13: "13:00"})
    closes = runs_of("105", ("100.50", 7), "105", "100.50", "101", ("100.50", 4))
    sdv = sd(closes)
    vol = ("complete", sdv, cal.down((17, 3)))
    base = {3: "h105", 11: "h105", 13: "hE", 15: miss}
    rs = []
    for g in ALL:
        d = {"14:30": dec_none(g, "101.65", V14["14:30"], 0, "none", [BUMF])}
        rs.append(R(g, run(g, cal, 18, 18, STRICT), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, 0, [BUMF], vol=vol)},
            "trades": [], "decisions": {cal(18): d}, "cell": ONE},
            "At 14:30 t-5 is absent_calendar and t-3 is unknown. The verified absence decides: "
            "undefined_market_fact. No position is opened; a priced zero."))
    cases.append(case("b-flat", "W-strict. As (a), and t-5 (day 13) closed at 13:00. The file "
                      "is flat at 14:30.", inp(cal, mix(base, {18: "T14"}), gap), rs))
    rs = strict_long_runs(cal, sdv, "t-5", late=("14:30",))
    cases.append(case("b-open", "W-strict. As (a), and t-5 (day 13) closed at 13:00. A long is "
                      "opened at the 10:00 decision.", inp(cal, mix(base, {18: "L"}), gap),
                      rs))
    fixture("B-36", "W-strict: an unknown observation, alone and beside a verified absence",
            cases, [(CODE, NO_WINDOW_RULE)])


CBU, HBU = "closed_band_undefined", "held_band_undefined"


def strict_long_runs(cal, sdv, which, late=("14:00", "15:30"), side=1):
    """An L (or S) day under W-strict whose band is undefined from 13:30 on."""
    rs = []
    v = vL if side == 1 else vS
    px, word = ("103", "long") if side == 1 else ("97", "short")
    for g in ALL:
        sh = shares(g, A0, sdv)
        vol = ("complete", sdv, cal.down((17, 3)))
        early = {"10:00": dec(g, px, S01, HI, LO, v("10:00"), "complete", cal.down((17, 4)), [],
                              0, "open_" + word),
                 "13:00": dec(g, px, S01, HI, LO, v("13:00"), "complete", cal.down((17, 4)), [],
                              side, "none")}
        # exit
        if g.exec:
            t = trade(g, cal(18), side, sh, "10:01", "103.10" if side == 1 else "96.90",
                      "13:31", "102.80" if side == 1 else "97.20", "signal", [CBU])
        else:
            t = trade(g, cal(18), side, sh, "09:59", px, "13:29", px, "signal", [CBU])
        d = dict(early)
        d["13:30"] = dec_none(g, px, v("13:30"), side, "close", [BUMF, CBU])
        for tau in late:
            d[tau] = dec_none(g, px, v(tau), 0, "none", [BUMF])
        exp = {"status": "completed",
               "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF, CBU], vol=vol)},
               "trades": [t], "decisions": {cal(18): d}, "cell": ONE}
        if g.exec:
            exp["orders"] = [order(cal(18), "open", side, sh, "10:00", "10:01",
                                   "103.10" if side == 1 else "96.90"),
                             order(cal(18), "close", side, sh, "13:30", "13:31",
                                   "102.80" if side == 1 else "97.20")]
        rs.append(R(g, run(g, cal, 18, 18, dict(STRICT, strict_undefined_action="exit")), exp,
                    "%s closed at 13:00, so the band is undefined from the 13:30 decision (bar "
                    "13:29). One closing order at 13:30, priced at %s; nothing is sent from "
                    "14:00 to 15:30. %s. %s." % (
                        which, "the open of bar 13:31" if g.exec else "p[13:30]",
                        size_why(g, A0, sdv, sh), tw(t))))
        # hold
        t = (L_trade if side == 1 else S_trade)(g, cal(18), sh)
        t["flags"] = sorted(t["flags"])
        d = dict(early)
        for tau in ("13:30",) + tuple(late):
            d[tau] = dec_none(g, px, v(tau), side, "none", [BUMF, HBU])
        exp = {"status": "completed",
               "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF, HBU] + g.sx,
                                         vol=vol)},
               "trades": [t], "decisions": {cal(18): d}, "cell": ONE}
        if g.exec:
            exp["orders"] = [order(cal(18), "open", side, sh, "10:00", "10:01",
                                   "103.10" if side == 1 else "96.90")]
        rs.append(R(g, run(g, cal, 18, 18, dict(STRICT, strict_undefined_action="hold")), exp,
                    "hold: no order and no stop check from 13:30 to 15:30; the scheduled exit "
                    "closes at the last close. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
    return rs


def plus(tau, sec):
    h, m = tau.split(":")
    x = int(h) * 3600 + int(m) * 60 + sec
    return "%02d:%02d:%02d" % (x // 3600, x // 60 % 60, x % 60)


def order(date, kind, side, sh, tau, bar, ref):
    """A filled E1 order with the delays 1, 0, 1, 1 s counted from tau."""
    return {"date": date, "kind": kind, "side": side, "shares": sh,
            "decision_bar_end_ts": plus(tau, 0), "data_available_ts": plus(tau, 1),
            "decision_ts": plus(tau, 1), "order_submit_ts": plus(tau, 2),
            "order_live_ts": plus(tau, 3), "fill_ref_bar_start_ts": plus(tau, 60),
            "lifetime_rule": "F-AX3" if kind == "open" else None,
            "entry_expiry_ts": plus(tau, 120) if kind == "open" else None,
            "outcome": "filled", "gap_class": None, "fill_ts": plus(bar, 0),
            "ref_price": F(ref), "fill_class": NEXT}


# ================================================================ B-37

def b37():
    cases = []
    sig = avg(("0.01", 13), ("0.024", 1))
    old = {"use": "h105", "bars": {"14:29": up_close("102.40")}}
    specs = [
        ("a", "Bar 09:30 of t-3 (day 15) is missing with G-notrade and bar 14:29 with G-data.",
         {}, {"use": "h", "omit": ["09:30", "14:29"]},
         [(15, "09:30", "G-notrade"), (15, "14:29", "G-data")], (), "absent_notrade", "100.50",
         "Row 2 of the status table is tested before row 5: absent_notrade."),
        ("b", "Bar 09:30 of t-3 (day 15) is missing with G-data; every bar from 09:31 to 15:29 "
         "with G-halt, so each decision bar m is in the case of the row. Bars 15:30 to 15:59 "
         "exist, so the close of t-3 is known.", {},
         {"use": "h", "omit": ["09:30-15:29"]},
         [(15, "09:30", "G-data"), (15, "09:31-15:29", "G-halt")],
         [(15, "09:31:00", "15:30:00")], "absent_halt", "100.50",
         "Row 3 is tested before row 4: absent_halt, although bar 09:30 is unknown."),
        ("c", "t-3 (day 15) closed at 13:00. Its minutes after the close have no bar and the "
         "file holds no class for them.", {15: "13:00"}, "hE", (), (), "absent_calendar", "101",
         "Row 1 needs the calendar only: absent_calendar."),
    ]
    for key, what, early, day15, gaps, halts, st, dc, reason in specs:
        cal = Cal(18, early)
        data = inp(cal, {3: old, 11: "h105", 15: day15, 18: "T14"}, gaps, halts)
        sdv = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 3), dc, ("100.50", 2)))
        win, passed, rs = cal.down((17, 16), (14, 3)), [[cal(15), st]], []
        for g in ALL:
            sh = shares(g, A0, sdv)
            t = T14_trade(g, cal(18), sh)
            d = {"14:30": dec(g, "101.65", sig, HI, LO, V14["14:30"], "substituted", win, passed,
                              0, "open_long"),
                 "15:00": dec(g, "102", S01, HI, LO, V14["15:00"], "substituted", win, passed, 1,
                              "none")}
            if key != "c":
                d["10:00"] = dec(g, "100", S01, HI, LO, F("100"), "substituted", win, passed, 0,
                                 "none")
            else:
                d["10:00"] = dec(g, "100", S01, HI, LO, F("100"), "complete", cal.down((17, 4)),
                                 [], 0, "none")
            rs.append(R(g, run(g, cal, 18, 18), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], g.sx,
                                          vol=("complete", sdv, cal.down((17, 3))))},
                "trades": [t], "decisions": {cal(18): dict(sorted(d.items()))}, "cell": ONE},
                "%s W-substitute passes t-3 over and the window is t-1, t-2, t-4 to t-15. At "
                "14:30 sigma = (13 x 0.01 + 0.024)/14 = 0.011, UB 101.6055, p 101.65: long. %s. "
                "%s." % (reason, size_why(g, A0, sdv, sh), tw(t))))
        cases.append(case(key, "W-substitute. t is day 18. " + what, data, rs))
    for key, rows in (("d", False), ("d-vendor-rows", True)):
        cal = Cal(18, skip=("2099-01-19",))      # a Monday; day 11 is then Tuesday the 20th
        days = {3: old, 11: "h105", 18: "T14"}
        if rows:
            days["2099-01-19"] = "h24"
        data, rs, sdv = inp(cal, days), [], sd(STD18)
        for g in ALL:
            sh = shares(g, A0, sdv)
            t = T14_trade(g, cal(18), sh)
            rs.append(R(g, run(g, cal, 18, 18), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], g.sx,
                                          vol=("complete", sdv, cal.down((17, 3))))},
                "trades": [t],
                "decisions": {cal(18): {"14:30": dec(
                    g, "101.65", S01, HI, LO, V14["14:30"], "complete", cal.down((17, 4)), [], 0,
                    "open_long")}}, "cell": ONE},
                "2099-01-19 is not in the calendar. It takes no slot and has no status: the 14 "
                "slots are the 14 sessions before t, day 17 to day 4, across it. sigma = 0.01, "
                "UB = 101.505, p = 101.65: long. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
        cases.append(case(key, "W-substitute. t is day 18. 2099-01-19 lies between window "
                          "sessions day 10 and day 11 and is a holiday." + (
                              " The vendor delivers bars on it all the same, with moves of "
                              "0.024; they are outside the calendar and are not read."
                              if rows else ""), data, rs))
    fixture("B-37", "The status of one window observation", cases, [(CODE, NO_WINDOW_RULE)])


# ================================================================ B-38, B-39, B-48

NTV = "no_trade_vol_undefined"
NTP = "no_trade_pc_undefined"
DQ = "data_quality_unresolved"
C31 = runs_of(("100.50", 3), "104", ("100.50", 4), "105", ("100.50", 3), "105", ("100.50", 2))
C31_FLAT = runs_of(("100.50", 8), "105", ("100.50", 3), "105", ("100.50", 2))


def vol_undefined_run(g, cal, t, why):
    return R(g, run(g, cal, t, t), {
        "status": "completed",
        "sessions": {cal(t): ses(g, "priced", A0, 0, [NTV],
                                 vol=("undefined_market_fact", None, None))},
        "trades": [], "cell": ONE}, why)


def b38():
    cases = []
    closed = {4: "h105", 12: "h105", 15: None, 19: "L", 24: "h105", 28: "h105", 31: "L"}
    g15 = [(15, "09:30-15:59", "G-notrade")]
    cal = Cal(31)
    win19 = cal.down((18, 16), (14, 4))

    def contrast(cal):
        out = []
        for g in B01:
            t = L_trade(g, cal(19), 1000)
            out.append(R(g, run(g, cal, 19, 19), {
                "status": "completed",
                "sessions": {cal(19): ses(g, "priced", A0, t["net"], g.sx)},
                "trades": [t],
                "decisions": {cal(19): {"10:00": dec(
                    g, "103", S01, HI, LO, vL("10:00"), "substituted", win19,
                    [[cal(15), "absent_notrade"]], 0, "open_long")}}, "cell": ONE},
                "For contrast: a file that reads no sd trades. The band window passes t-4 over. "
                "floor(100000/100) = 1000. " + tw(t)))
        return out

    why = ("The 15 closes are t-15 to t-1 (days 4 to 18) and that of t-4 (day 15) is absent on "
           "verified evidence: undefined_market_fact. No sd, no trade, a priced zero. The day "
           "has the prices of a long at 10:00, and nothing is opened.")
    rs = [vol_undefined_run(g, cal, 19, why) for g in B2S] + contrast(cal)
    for g in B2S:
        exp = {cal(16): brief("priced", [NTP, NTV], net=0, A=100000, pc_status="undefined",
                              PC_raw=None, PC=None, vol_window_status="undefined_market_fact",
                              sigma_d=None, vol_dates=None)}
        for k in range(17, 31):
            exp[cal(k)] = brief("priced", [NTV], net=0, A=100000,
                                vol_window_status="undefined_market_fact", sigma_d=None,
                                vol_dates=None)
        sdv = sd(C31)
        sh = shares(g, A0, sdv)
        t = L_trade(g, cal(31), sh)
        exp[cal(31)] = ses(g, "priced", A0, t["net"], g.sx,
                           vol=("complete", sdv, cal.down((30, 16))))
        rs.append(R(g, run(g, cal, 16, 31), {
            "status": "completed", "sessions": exp, "trades": [t],
            "cell": cell("complete", 16, 16, 0)},
            "The close of day 15 is among the 15 closes of days 16 to 30 (t-3 to t+11): each is "
            "a priced zero. Day 16 has no previous close either. Day 31 (t+12) reads the closes "
            "of days 16 to 30: complete. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
    cases.append(case("no-close", "t is day 19. No trade printed in session t-4 (day 15): every "
                      "regular minute is G-notrade.", inp(cal, closed, g15), rs))

    cal = Cal(19)
    c = {4: "h105", 12: "h105", 15: None, 19: "L"}
    d = mix(c, {3: {"use": "h", "bars": {"15:59": up_close("110.00")}}})
    cases.append(case("changed-t-16", "As no-close, with the last close of t-16 (day 3) at "
                      "110.00 instead of 100.50.", inp(cal, d, g15), [vol_undefined_run(
                          g, cal, 19, "The output is that of case no-close: the close of t-16 is "
                          "not among the 15 and no older close is drawn on.") for g in B2S]))
    d = mix(c, {11: {"use": "h", "omit": ["15:59"]}})
    cases.append(case("with-g-data", "As no-close, and the last bar of t-8 (day 11) is missing "
                      "with G-data.", inp(cal, d, g15 + [(11, "15:59", "G-data")]),
                      [vol_undefined_run(
                          g, cal, 19, "Of the 15 closes one is absent on verified evidence (day "
                          "15) and one is unknown (day 11). The verified absence is tested "
                          "first: undefined_market_fact, a priced zero.") for g in B2S]))
    cal = Cal(19, {15: "13:00"})
    closes = runs_of("105", ("100.50", 7), "105", ("100.50", 2), "101", ("100.50", 3))
    sdv, rs = sd(closes), []
    d = mix(c, {15: {"use": "hE", "segments": [["13:00", "15:59", "110.00", 1000]]}})
    for g in B2S:
        sh = shares(g, A0, sdv)
        t = L_trade(g, cal(19), sh)
        rs.append(R(g, run(g, cal, 19, 19), {
            "status": "completed",
            "sessions": {cal(19): ses(g, "priced", A0, t["net"], g.sx,
                                      vol=("complete", sdv, cal.down((18, 4))))},
            "trades": [t], "cell": ONE},
            "The last regular bar of day 15 is 12:59, close 101.00. The vendor's bars from 13:00 "
            "at 110.00 are not regular bars and are not read. Closes, day 4 to day 18: 105, 7 x "
            "100.50, 105, 2 x 100.50, 101, 3 x 100.50. %s. %s." % (
                size_why(g, A0, sdv, sh), tw(t))))
    cases.append(case("early-close", "t is day 19. Session t-4 (day 15) closed at 13:00; the "
                      "file also holds vendor bars after 13:00.", inp(cal, d), rs))
    fixture("B-38", "A close in the volatility window is absent on verified evidence; an early "
            "close is not", cases,
            [(CODE, "The row names the three files that follow SPEC 4.9. The volatility of the "
              "B2 code files is SPEC 4.10: B-40, B-41 (c) and B-62.")])


def vol_unresolved_open(g, cal, t, why, st="unresolved"):
    """An L day in a B2 file whose volatility window is unresolved."""
    tr = L_trade(g, cal(t), None)
    return R(g, run(g, cal, t, t), {
        "status": "completed",
        "sessions": {cal(t): ses(g, "unpriced", A0, None, [DQ] + g.sx, ["vol_window"],
                                 vol=(st, None, None))},
        "trades": [tr],
        "decisions": {cal(t): {"10:00": dec(g, "103", S01, HI, LO, vL("10:00"), "complete",
                                            cal.down((t - 1, t - 14)), [], 0, "open_long")}},
        "cell": cell("incomplete", 1, 0, 1, own=[cal(t)])}, why + " " + tw(tr) + ".")


def b39():
    cases = []
    miss = {"use": "h", "omit": ["15:59"]}
    g15 = [(15, "15:59", "G-data")]
    base = {4: "h105", 12: "h105", 15: miss, 19: "L"}
    why = ("The close of t-4 (day 15) is unknown, so sd and the share count are unknown. The "
           "10:00 decision opens a long, so the session has no recorded return. The prices and "
           "the result per share are formed (IC-37). No F-B5 zero and no 4x size.")
    cal = Cal(19)

    def contrast():
        out = []
        for g in B01:
            t = L_trade(g, cal(19), 1000)
            out.append(R(g, run(g, cal, 19, 19), {
                "status": "completed",
                "sessions": {cal(19): ses(g, "priced", A0, t["net"], g.sx)}, "trades": [t],
                "cell": ONE}, "For contrast: a file that reads no sd is not affected by the "
                "close of t-4. " + tw(t)))
        return out
    cases.append(case("opens-g-data", "t is day 19, a long day. The last regular bar of t-4 "
                      "(day 15) is missing with G-data.", inp(cal, base, g15),
                      [vol_unresolved_open(g, cal, 19, why) for g in B2S] + contrast()))
    bad = mix(base, {15: {"use": "h", "bars": {"15:59": ["100.00", "100.50", "100.00",
                                                            "106.00", 1]}}})
    cases.append(case("opens-invalid", "t is day 19, a long day. The last bar of t-4 (day 15) "
                      "exists and its close, 106.00, lies above its high, 100.50.",
                      inp(cal, bad), [vol_unresolved_open(g, cal, 19, why) for g in B2S]))

    cal = Cal(31)
    data = inp(cal, {4: "h105", 12: "h105", 15: miss, 24: "h105", 28: "h105", 31: "L"}, g15)
    rs = []
    for g in B2S:
        rs.append(R(g, run(g, cal, 19, 19), {
            "status": "completed",
            "sessions": {cal(19): ses(g, "priced", A0, 0, [], vol=("unresolved", None, None))},
            "trades": [],
            "decisions": {cal(19): {"10:00": dec(g, "101", S01, HI, LO, None, "complete",
                                                 cal.down((18, 5)), [], 0, "none")}},
            "cell": ONE},
            "p = 101 at every decision, inside 99 and 101.505: no signal, so the return is zero "
            "whatever the share count. Priced; the status stays on the row."))
        rs[-1]["expect"]["decisions"][cal(19)]["10:00"].pop("vwap")
        exp = {cal(k): brief("priced", [], net=0, A=100000, vol_window_status="unresolved",
                             sigma_d=None, vol_dates=None) for k in range(17, 31)}
        sdv = sd(C31_FLAT)
        sh = shares(g, A0, sdv)
        t = L_trade(g, cal(31), sh)
        exp[cal(31)] = ses(g, "priced", A0, t["net"], g.sx,
                           vol=("complete", sdv, cal.down((30, 16))))
        rs.append(R(g, run(g, cal, 17, 31), {
            "status": "completed", "sessions": exp, "trades": [t],
            "cell": cell("complete", 15, 15, 0)},
            "The closes read by days 17 to 30 include that of day 15 and none opens a position: "
            "priced zeros with vol_window_status = unresolved. Day 31 (t+12) reads the closes "
            "of days 16 to 30: complete. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
        rs.append(R(g, run(g, cal, 16, 16), {
            "status": "completed",
            "sessions": {cal(16): ses(g, "unpriced", A0, None, [DQ], ["previous_close"],
                                      pc=PC_NONE, vol=("unresolved", None, None))},
            "trades": [], "cell": cell("incomplete", 1, 0, 1, own=[cal(16)])},
            "The first of the 15 sessions after t-4. Its volatility window is unresolved too, "
            "and its previous close is the unknown one, which leaves it unpriced before any "
            "decision (IC-14)."))
    cases.append(case("opens-none", "t is day 19, a day without a signal. The last regular bar "
                      "of t-4 (day 15) is missing with G-data.", data, rs))
    cases.append(recovered_vol_case("opens-g-data-recovered"))
    fixture("B-39", "A close in the volatility window is unknown", cases,
            [(CODE, "The row names the files that follow SPEC 4.9. The B2 code files with an "
              "absent last bar are B-40.")])


def recovered_vol_case(name):
    cal = Cal(19)
    sec = (False, True, {15: {"15:59": up_close("104.00")}})
    data = inp(cal, {4: "h105", 12: "h105", 15: {"use": "h", "omit": ["15:59"]}, 19: "L"},
               [(15, "15:59", "G-data")], (), sec)
    sdv = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 2), "104", ("100.50", 3)))
    rs = []
    for g in B2S:
        sh = shares(g, A0, sdv)
        t = L_trade(g, cal(19), sh)
        rs.append(R(g, run(g, cal, 19, 19), {
            "status": "completed",
            "sessions": {cal(19): ses(g, "priced", A0, t["net"],
                                      ["recovered_second_source"] + g.sx,
                                      vol=("complete", sdv, cal.down((18, 4))))},
            "trades": [t], "cell": cell("complete_recovered", 1, 1, 0, rec=[cal(19)])},
            "The close of day 15 is recovered at 104.00. The 15 closes are all values and the "
            "14 returns each cover one session. Closes, day 4 to day 18: 105, 7 x 100.50, 105, 2 "
            "x 100.50, 104, 3 x 100.50. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
    return case(name, "t is day 19, a long day. The last regular bar of t-4 (day 15) is missing "
                "with G-data and present in an unadjusted second source with a convention "
                "proof.", data, rs)


def b48():
    cal = Cal(19)
    data = inp(cal, {4: "h105", 12: "h105", 15: {"use": "h", "omit": ["15:59"]}, 19: "L"},
               [(15, "15:59", "G-data")], (), (True, True, {15: {"15:59": up_close("104.00")}}))
    cases = [recovered_vol_case("a"),
             case("b", "As (a), but the second source holds the bar as an adjusted series only.",
                  data, [vol_unresolved_open(
                      g, cal, 19, "An adjusted series is not used: the close of t-4 stays "
                      "unknown and the output is that of the first run of B-39.") for g in B2S])]
    fixture("B-48", "The missing close of B-39 is present in the second source", cases,
            [(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"],
              "The file reads no daily volatility and the bar in question enters no other input "
              "of session t. B-39 states its output."),
             (CODE, "The row names the B2-paper and B2-exec files. A code file has no "
              "vol_window_rule.")])


# ================================================================ code files

class C(object):
    """One code file."""

    def __init__(self, spec):
        self.spec, self.specs = spec, [spec]
        self.b2, self.py = spec.startswith("B2"), spec.endswith("py")


B1PY, B1ML, B2PY, B2ML = (C(x) for x in CODE)
FOUR = [B1PY, B1ML, B2PY, B2ML]
L_UNRES = "literal, inputs unresolved"
L_EQ = "literal, equity from an unresolved session"
L_RESTART = "literal, equity restarted after a skipped row"
LIU = "literal_input_unresolved"


def dsd(closes):
    """Sample standard deviation, in doubles, of the returns between the stated closes."""
    c = [float(x) for x in closes]
    r = [b / a - 1 for a, b in zip(c, c[1:])]
    m = sum(r) / len(r)
    return math.sqrt(sum((x - m) ** 2 for x in r) / (len(r) - 1))


def dmean(*pairs):
    """Mean, in doubles, of stated (close, open, how many) moves."""
    x = [abs(float(c) / float(o) - 1) for c, o, n in pairs for _ in range(n)]
    return sum(x) / len(x)


def near(x):
    """Nearest whole number, refusing a figure near an exact half (B-10)."""
    n = int(math.floor(x + 0.5))
    assert abs(x - math.floor(x) - 0.5) > 1e-3, "too close to a half: %r" % x
    return n


def crun(cal, last=None, hist=None):
    r = {"first": cal(hist or 1), "last": cal(last or cal.n)}
    if hist:
        r["history_start"] = cal(hist)
    return r


FIRST = {"literal_row": "not_in_loop", "literal_input_status": None, "literal_aum_source": None,
         "aum_read": None, "shares": None, "orders": None, "gross": None, "commission": None,
         "net": None, "ret": None, "aum": 100000, "flags": []}


def skipped(status="resolved", **more):
    e = {"literal_row": "skipped", "literal_input_status": status, "literal_aum_source": None,
         "aum_read": None, "shares": None, "orders": None, "gross": None, "commission": None,
         "net": None, "ret": None, "aum": 100000,
         "flags": [] if status == "resolved" else [LIU]}
    e.update(more)
    return e


def absent(status):
    return {"literal_row": "absent", "literal_input_status": status, "literal_aum_source": None,
            "aum_read": None, "shares": None, "orders": None, "gross": None, "commission": None,
            "net": None, "ret": None, "aum": None, "flags": []}


class Chain(object):
    """The reconciliation table of one code file. Each processed day is given its lever, its
    result per share, its order count, its status and its labels; the class only does the
    equity arithmetic of the listing: size from the row read, write the row."""

    def __init__(self, c, cal):
        self.c, self.cal, self.aum = c, cal, 100000.0
        self.sessions, self.trades, self.words = {}, [], []

    def day(self, k, lever, per_share=0.0, orders=0, status="resolved", labels=(),
            src="written", vol="skip", pc=None, oday=100.0, keep=True, read=None):
        A = self.aum if read is None else read
        sh = near(A * lever / oday)
        gross = per_share * sh
        comm = orders * max(0.35, 0.0035 * sh)
        net = gross - comm
        self.aum = A + net
        e = {"literal_row": "processed", "literal_input_status": status,
             "literal_aum_source": src, "aum_read": A, "shares": sh, "orders": orders,
             "gross": gross, "commission": comm, "net": net, "ret": net / A, "aum": self.aum,
             "Oday": oday, "labels": sorted(labels),
             "flags": [] if status == "resolved" else [LIU]}
        if pc is not None:
            e["prev_close_adjusted"] = pc
        if vol != "skip" or not self.c.b2:
            e["spy_dvol"] = vol if self.c.b2 else None
        if keep:
            self.sessions[self.cal(k)] = e
        if orders:
            self.words.append("day %d: round(%s x %s / %s) = %d shares, %s a share, %d orders at "
                              "%s, net %s" % (k, s(A, 4), s(lever, 6), s(oday), sh,
                                              s(per_share), orders, s(comm / orders, 4),
                                              s(net, 4)))
        return sh

    def trade(self, k, side, sh, ebar, eref, xbar, xref, xtype="scheduled"):
        res = side * (float(xref) - float(eref))
        self.trades.append({
            "date": self.cal(k), "side": side, "shares": sh, "entry_bar": ebar,
            "entry_ref": float(eref), "entry_price": float(eref), "exit_bar": xbar,
            "exit_ref": float(xref), "exit_price": float(xref), "exit_type": xtype,
            "result_per_share": res, "net": sh * res - 2 * max(0.35, 0.0035 * sh), "flags": []})

    def long(self, k, lever, **kw):
        """An L day: +1 from the row after 09:59 to the last row."""
        sh = self.day(k, lever, 104.0 - 103.0, 2, **kw)
        self.trade(k, 1, sh, "09:59", "103", "15:59", "104")

    def short(self, k, lever, ebar="09:59", **kw):
        sh = self.day(k, lever, 97.0 - 96.0, 2, **kw)
        self.trade(k, -1, sh, ebar, "97", "15:59", "96")


def cdec(p, sig, hi, lo, vwap, signal):
    return {"p": float(p), "sigma": sig, "UB": float(hi) * (1 + sig), "LB": float(lo) * (1 - sig),
            "vwap": float(vwap), "signal": signal}


def cexp(ch, decisions=None, incomplete=False):
    e = {"status": "completed", "sessions": ch.sessions, "trades": ch.trades}
    if decisions:
        e["decisions"] = decisions
    e["cell"] = {"withheld": "F-B12", "class": "incomplete" if incomplete else None}
    return e


CLASS_Q = ("IC-36 names the fill classes of paper, notebook and -exec files and not those of the "
           "code files of Strategy B. SPEC 4.4 and 4.10 give the price (the decision row's own "
           "close) and no class. entry_class and exit_class are left out of every code-file "
           "trade here. Reading that seems meant: idealised:same_print_as_decision for both.")
LAB_Q = ("INTERFACE 3.1 gives `labels` 'on processed days'. It does not say whether the field is "
         "null or an empty list on the first day, a skipped day and an absent session. Left out "
         "there.")


# ================================================================ B-40

def b40():
    cases = []
    cal = Cal(34)
    miss = {"use": "h", "omit": ["15:59"], "bars": {"15:58": up_close("102.00")}}
    base = {5: "h105", 12: "h105", 21: "h105", 28: "h105", 33: "L", 34: "S"}
    rs = []

    def paper(why0):
        out = []
        for g in B2S:
            out.append(R(g, run(g, cal, 18, 18), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "unpriced", A0, None, [DQ], ["previous_close"],
                                          pc=PC_NONE, vol=("unresolved", None, None))},
                "trades": [], "cell": cell("incomplete", 1, 0, 1, own=[cal(18)])},
                why0 + " s+1 also reads it as its previous close and is unpriced for that."))
            exp = {cal(k): brief("priced", [], net=0, A=100000, vol_window_status="unresolved",
                                 sigma_d=None, vol_dates=None) for k in range(19, 33)}
            sdv = sd(runs_of(("100.50", 3), "105", ("100.50", 6), "105", ("100.50", 4)))
            sh = shares(g, A0, sdv)
            t = L_trade(g, cal(33), sh)
            exp[cal(33)] = ses(g, "priced", A0, t["net"], g.sx,
                               vol=("complete", sdv, cal.down((32, 18))))
            out.append(R(g, run(g, cal, 19, 33), {
                "status": "completed", "sessions": exp, "trades": [t],
                "cell": cell("complete", 15, 15, 0)},
                why0 + " The window is unresolved for s+1 to s+15 (days 18 to 32). None of days "
                "19 to 32 has a signal, so each is a priced zero. Day 33 (s+16) reads the closes "
                "of days 18 to 32: complete. %s. %s." % (size_why(g, A0, sdv, sh), tw(t))))
        return out

    rs += paper("The last bar of s (day 17) is missing with G-data: its close is unknown.")
    # Literal closes, day 1 on. The listing takes day 17's last bar present, 15:58 at 102.00.
    lit = dict((k, "100.50") for k in range(1, 35))
    lit.update({5: "105", 12: "105", 17: "102", 21: "105", 28: "105", 33: "104"})
    spans = {"B2-code-matlab": {17: (1, 16), 18: (2, 17), 24: (8, 23), 33: (17, 32),
                                34: (18, 33)},
             "B2-code-py": {17: (1, 15), 18: (2, 16), 24: (8, 22), 33: (17, 31), 34: (18, 32)}}
    for c in FOUR:
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        ch.sessions[cal(14)] = skipped()
        last_un = 33 if c.b2 else 18
        for k in range(15, 35):
            un = 17 <= k <= last_un
            lab = ([L_UNRES] if un else []) + ([L_EQ] if k >= 18 else [])
            sp = spans.get(c.spec, {}).get(k)
            v = dsd([lit[i] for i in range(sp[0], sp[1] + 1)]) if sp else None
            if not c.b2:
                lever, vol = 1.0, None
            elif k in (15, 16):
                lever, vol = 4.0, None
            elif sp:
                lever, vol = 0.02 / v, v
            else:
                lever, vol = None, "skip"
            if lever is None:          # status and labels only; no trade, equity unchanged
                ch.sessions[cal(k)] = {
                    "literal_row": "processed", "literal_input_status":
                    "unresolved" if un else "resolved", "literal_aum_source": "written",
                    "aum_read": 100000, "orders": 0, "net": 0, "ret": 0, "aum": 100000,
                    "labels": sorted(lab), "flags": [LIU] if un else []}
                continue
            kw = dict(status="unresolved" if un else "resolved", labels=lab, vol=vol,
                      src="unwritten" if k == 15 else "written",
                      pc=float(lit[k - 1]))
            if k == 33:
                ch.long(k, lever, **kw)
            elif k == 34:
                ch.short(k, lever, **kw)
            else:
                ch.day(k, lever, **kw)
        what = {"B2-code-matlab": "15 returns, closes k-16 to k-1: day 17's close is read by "
                "days 18 to 33 (s+1 to s+16).",
                "B2-code-py": "14 returns, closes k-16 to k-2: day 17's close is read by days 19 "
                "to 33 (s+2 to s+16), and by day 18 as its previous close."}.get(
                    c.spec, "No volatility is read: only day 18, through its previous close.")
        rs.append(R(c, crun(cal), cexp(ch, incomplete=True),
                    "The listing takes the last bar present on day 17, 15:58, close 102.00. %s "
                    "Day 17 itself is unresolved because one of its own minutes is unknown "
                    "(IC-41). Equity stays 100000 until day 33. The 4x size is on days 15 and "
                    "16 only. %s." % (what, "; ".join(ch.words))))
    cases.append(case("absent", "s is day 17. Its last regular bar is missing with G-data; the "
                      "last bar present is 15:58, close 102.00.",
                      inp(cal, mix(base, {17: miss}), [(17, "15:59", "G-data")]), rs))

    rs = paper("The last bar of s (day 17) exists and its close is not a number: invalid.")
    for c in FOUR:
        last_un = 33 if c.b2 else 18
        rs.append(R(c, crun(cal), {
            "status": "completed",
            "sessions": {cal(k): {"literal_input_status": "unresolved", "flags": [LIU]}
                         if 17 <= k <= last_un else {"literal_input_status": "resolved",
                                                     "flags": []} for k in range(14, 35)},
            "cell": {"withheld": "F-B12", "class": "incomplete"}},
            "The same sessions as in case absent read the close. Only the status is stated: the "
            "literal sizing with a value that is not finite is NOT VERIFIED, so no share count, "
            "trade or volatility is given."))
    bad = {"use": "h", "bars": {"15:59": ["100.00", "100.50", "100.00", "NaN", 1]}}
    cases.append(case("not-finite", "s is day 17. Its last regular bar exists and its close is "
                      "NaN.", inp(cal, mix(base, {17: bad})), rs))
    fixture("B-40", "The last bar of one session is absent, or its close is not a number, in "
            "each of the three volatility calculations", cases,
            [(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"],
              "The row is about the three daily-volatility calculations. These files read none; "
              "a missing previous close is B-26 and B-27.")],
            ["The literal sizing, volatility and trades of the code files when a kept close is "
             "not a finite number: whether the loaders drop such a row is NOT VERIFIED (SPEC "
             "4.10, VAL B-40). Not written."],
            [CLASS_Q, LAB_Q,
             "The row gives the code files' unresolved sessions as s+1 (or s+2) to s+16 and does "
             "not mention s. IC-41 also covers 'every regular minute of the day', so s itself, "
             "whose own last minute is unknown, is unresolved. The fixture follows IC-41."])


# ================================================================ B-41

def b41():
    cases = []
    cal = Cal(31)
    miss = {"use": "h", "omit": ["14:29"]}
    lit = dict((k, "100.50") for k in range(1, 32))
    lit.update({4: "105", 12: "105", 19: "102.50"})
    spans = {"B2-code-matlab": {17: (1, 16), 19: (3, 18), 31: (15, 30)},
             "B2-code-py": {17: (1, 15), 19: (3, 17), 31: (15, 29)}}
    for key, what, gaps, un in (
            ("a", "with a verified cause, G-notrade", [(16, "14:29", "G-notrade")], False),
            ("b-g-data", "with G-data", [(16, "14:29", "G-data")], True),
            ("b-no-class", "with no class", [], True)):
        days = {4: {"use": "h105", "bars": {"14:29": up_close("102.40")}}, 12: "h105", 16: miss,
                19: "T14"}
        rs = []
        for c in FOUR:
            ch = Chain(c, cal)
            ch.sessions[cal(1)] = dict(FIRST)
            for k in range(2, 15):
                ch.sessions[cal(k)] = skipped()
            for k in range(15, 32):
                bad = un and 16 <= k <= 30
                lab = ([L_UNRES] if bad else []) + ([L_EQ] if un and k >= 17 else [])
                st = "unresolved" if bad else "resolved"
                sp = spans.get(c.spec, {}).get(k)
                v = dsd([lit[i] for i in range(sp[0], sp[1] + 1)]) if sp else None
                if not c.b2:
                    lever, vol = 1.0, None
                elif k in (15, 16):
                    lever, vol = 4.0, None
                elif sp:
                    lever, vol = 0.02 / v, v
                else:
                    lever = None
                if lever is None:
                    ch.sessions[cal(k)] = {
                        "literal_row": "processed", "literal_input_status": st,
                        "literal_aum_source": "written", "aum_read": ch.aum, "orders": 0,
                        "net": 0, "ret": 0, "aum": ch.aum, "labels": sorted(lab),
                        "flags": [LIU] if bad else []}
                    continue
                kw = dict(status=st, labels=lab, vol=vol, pc=float(lit[k - 1]),
                          src="unwritten" if k == 15 else "written")
                if k == 19:
                    sh = ch.day(k, lever, 102.5 - 101.65, 2, **kw)
                    ch.trade(k, 1, sh, "14:29", "101.65", "15:59", "102.50")
                else:
                    ch.day(k, lever, **kw)
            sg = dmean(("102.40", "100", 1), ("101", "100", 13))
            dd = {cal(19): {
                "14:30": cdec("101.65", sg, HI, LO, V14["14:30"], 1),
                "15:00": cdec("102", dmean(("101", "100", 14)), HI, LO, V14["15:00"], 1)}}
            rs.append(R(c, crun(cal), cexp(ch, dd, un),
                        "t is day 19. At 14:29 the 14 rows before day 19 are days 18, 17 and 15 "
                        "to 4: day 16 has no row and day 4, with a move of 0.024, comes in. sigma "
                        "= (13 x 0.01 + 0.024)/14 = 0.011, UB = 101.6055, close 101.65: +1. The "
                        "figures are the same in cases a and b. %s %s." % (
                            "Every absence is a verified market fact: resolved." if not un else
                            "Day 16 holds an unknown minute; the 14:29 windows of days 17 to 30 "
                            "(16+14) use or pass over it; the window of day 31 is days 30 to 17.",
                            "; ".join(ch.words))))
        cases.append(case(key, "t is day 19. Bar 14:29 of day t-3 (day 16) is absent from the "
                          "file %s." % what, inp(cal, days, gaps), rs))

    # (c) a whole session absent
    cal = Cal(34)
    days = {5: "h24", 8: "h105", 17: None, 18: "h105", 20: "L", 25: "h105"}
    lit = dict((k, "100.50") for k in range(1, 35))
    lit.update({8: "105", 18: "105", 20: "104", 25: "105"})
    # Sessions whose closes each figure reads; 17 is not in the file.
    reads = {"B2-code-matlab": {18: list(range(1, 17)), 20: list(range(3, 17)) + [18, 19],
                                33: [16] + list(range(18, 33)), 34: list(range(18, 34))},
             "B2-code-py": {18: list(range(1, 16)), 20: list(range(3, 17)) + [18],
                            33: [16] + list(range(18, 32)), 34: list(range(18, 33))}}
    rs = []
    for c in FOUR:
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        for k in range(2, 15):
            ch.sessions[cal(k)] = skipped()
        ch.sessions[cal(17)] = absent("unresolved")
        last_un = 33 if c.b2 else 31
        for k in [15, 16] + list(range(18, 35)):
            bad = 18 <= k <= last_un
            lab = ([L_UNRES] if bad else []) + ([L_EQ] if k >= 19 else [])
            rd = reads.get(c.spec, {}).get(k)
            v = dsd([lit[i] for i in rd]) if rd else None
            if not c.b2:
                lever, vol = 1.0, None
            elif k in (15, 16):
                lever, vol = 4.0, None
            elif rd:
                lever, vol = 0.02 / v, v
            else:
                lever = None
            if lever is None:
                ch.sessions[cal(k)] = {
                    "literal_row": "processed", "literal_input_status":
                    "unresolved" if bad else "resolved", "literal_aum_source": "written",
                    "aum_read": ch.aum, "orders": 0, "net": 0, "ret": 0, "aum": ch.aum,
                    "labels": sorted(lab), "flags": [LIU] if bad else []}
                continue
            kw = dict(status="unresolved" if bad else "resolved", labels=lab, vol=vol,
                      pc=float(lit[16 if k == 18 else k - 1]),
                      src="unwritten" if k == 15 else "written")
            (ch.long if k == 20 else ch.day)(k, lever, **kw)
        sg = dmean(("102.40", "100", 1), ("101", "100", 13))
        dd = {cal(20): {"10:00": cdec("103", sg, HI, LO, vL("10:00"), 1),
                        "14:30": cdec("103", sg, HI, LO, vL("14:30"), 1)}}
        rs.append(R(c, crun(cal), cexp(ch, dd, True),
                    "Session 17 has no row. The band window of session 20 is sessions 19, 18 and "
                    "16 to 5, one day further back: session 5 has a move of 0.024 at every "
                    "decision bar, so sigma = 0.011 and UB = 101.6055. The return of session 18 "
                    "is its close, 105, over that of session 16, 100.50, and covers two "
                    "sessions. Band windows use or pass over session 17 on 18 to 31 (s+1 to "
                    "s+14)%s. %s." % (
                        "; volatility windows to 33 (s+16)" if c.b2 else "",
                        "; ".join(ch.words))))
    cases.append(case("c", "Calendar session s (day 17) is absent from the file and has no "
                      "class for any minute.", inp(cal, days), rs))
    fixture("B-41", "Code files: an absent row in the band window, and an absent session", cases,
            [(PAPER + EXEC, "The row is about code files. The same absences in a paper or -exec "
              "file are B-32, B-33 and B-31.")], questions=[CLASS_Q, LAB_Q])


# ================================================================ B-42 to B-44

def pc_undefined_runs(cal, why):
    rs = []
    for g in ALL:
        fl = [NTP, NTV] if g.b2 else [NTP]
        rs.append(R(g, run(g, cal, 18, 18), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, 0, fl, pc=PC_NONE,
                                      vol=("undefined_market_fact", None, None))},
            "trades": [], "cell": ONE},
            why + (" The same close is one of the 15 of the volatility window, which is "
                   "undefined by the same fact; every fact that holds is flagged (IC-14)."
                   if g.b2 else "")))
    return rs


CODE_ABSENT = (CODE, "A code file has no calendar and no class: it reads the previous day "
               "present. A session without rows is B-41 (c) and B-62.")


def b42():
    cal, cases = Cal(18), []
    base = {3: "h105", 11: "h105", 17: None, 18: "L"}
    why = ("No trade printed in t-1, so its close is undefined for any system: no trading in t, "
           "a priced zero. The day has the prices of a long at 10:00. No close of t-2 is used: "
           "PC_raw is null.")
    nt = [(17, "09:30-15:59", "G-notrade")]
    ha, hh = [(17, "09:30-15:59", "G-halt")], [(17, "09:30:00", None)]
    cases.append(case("all-notrade", "t is day 18. Every regular minute of t-1 (day 17) is "
                      "G-notrade.", inp(cal, base, nt), pc_undefined_runs(cal, why)))
    cases.append(case("all-halt", "The same file with every regular minute of t-1 G-halt, "
                      "under one halt record.", inp(cal, base, ha, hh),
                      pc_undefined_runs(cal, why + " The output is that of case all-notrade.")))
    cases.append(case("changed-t-2", "As all-notrade, with the last close of t-2 (day 16) at "
                      "105.00 instead of 100.50.", inp(cal, mix(base, {16: "h105"}), nt),
                      pc_undefined_runs(cal, why + " Changing the close of t-2 changes "
                                        "nothing.")))
    fixture("B-42", "The previous session has no regular bar; one class for every minute", cases,
            [CODE_ABSENT])


MIX = [(17, "09:30-10:59", "G-halt"), (17, "11:00-15:59", "G-notrade")]
MIXH = [(17, "09:30:00", "11:00:00")]


def b43():
    cal = Cal(18)
    data = inp(cal, {3: "h105", 11: "h105", 17: None, 18: "L"}, MIX, MIXH)
    fixture("B-43", "The previous session has no regular bar; a halt, then no trade", [
        case("mixed", "t is day 18. In t-1 (day 17) a halt record covers 09:30 to 11:00 and "
             "every later minute is G-notrade.", data, pc_undefined_runs(
                 cal, "Every regular minute is verified, in a mixture of the two classes: the "
                 "outcome is that of B-42."))], [CODE_ABSENT])


def b44():
    cal, cases = Cal(18), []
    base = {3: "h105", 11: "h105", 17: None, 18: "L"}
    for name, hole in (("one-g-data", [(17, "12:15", "G-data")]), ("one-no-class", [])):
        gaps = [MIX[0], (17, "11:00-12:14", "G-notrade")] + hole + [
            (17, "12:16-15:59", "G-notrade")]
        rs = []
        for g in ALL:
            rs.append(R(g, run(g, cal, 18, 18), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "unpriced", A0, None, [DQ], ["previous_close"],
                                          pc=PC_NONE, vol=("unresolved", None, None))},
                "trades": [], "cell": cell("incomplete", 1, 0, 1, own=[cal(18)])},
                "One minute of t-1 without verified evidence makes the session a data gap: the "
                "previous close is unknown (SPEC 4.8 case 3) and no order is modelled."))
        cases.append(case(name, "t is day 18. As B-43, but minute 12:15 of t-1 (day 17) has %s."
                          % ("class G-data" if hole else "no class"),
                          inp(cal, base, gaps, MIXH), rs))

    def recovered(pc_status, raw, flags, sdv, why):
        rs, win = [], cal.down((16, 3))
        for g in ALL:
            sh = shares(g, A0, sdv)
            t = L_trade(g, cal(18), sh)
            rs.append(R(g, run(g, cal, 18, 18), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], flags + g.sx,
                                          pc=(pc_status, raw, raw),
                                          vol=("complete", sdv, cal.down((17, 3))))},
                "trades": [t],
                "decisions": {cal(18): {"10:00": dec(
                    g, "103", S01, raw, LO, vL("10:00"), "substituted", win,
                    [[cal(17), "absent_halt"]], 0, "open_long")}},
                "cell": cell("complete_recovered", 1, 1, 0, rec=[cal(18)])},
                "%s UB = %s x 1.01 = %s, p = 103: long. In the band window t-1 has no bar 09:30 "
                "(G-halt) and is passed over. %s. %s." % (
                    why, raw, s(F(raw) * F("1.01")), size_why(g, A0, sdv, sh), tw(t))))
        return rs

    bar = ["101.00", "101.00", "101.00", "101.00", 1000]
    sdv = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 5), "101"))
    rec = ["recovered_second_source"]
    cases.append(case("last-minute-recovered", "t is day 18. As B-43, but the last regular "
                      "minute of t-1 (day 17), 15:59, is G-data and its bar, close 101.00, is in "
                      "an unadjusted second source with a convention proof.",
                      inp(cal, base, [MIX[0], (17, "11:00-15:58", "G-notrade"),
                                      (17, "15:59", "G-data")], MIXH,
                          (False, True, {17: {"15:59": bar}})),
                      recovered("recovered", "101.00", rec, sdv,
                                "The last regular bar is recovered: PC_raw = 101.00.")))
    cases.append(case("contradicted-last-minute", "t is day 18. As B-43: the primary classes "
                      "15:59 of t-1 G-notrade, and an unadjusted second source with a convention "
                      "proof holds a bar for it, close 101.00.",
                      inp(cal, base, MIX, MIXH, (False, True, {17: {"15:59": bar}})),
                      recovered("recovered", "101.00", rec, sdv,
                                "The bar contradicts the class: the minute is G-data and is "
                                "recovered. PC_raw = 101.00.")))
    bar = ["101.50", "101.50", "101.50", "101.50", 1000]
    sdv = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 5), "101.50"))
    cases.append(case("contradicted-earlier-minute", "As the case before, but the bar in the "
                      "second source is at 12:15, close 101.50.",
                      inp(cal, base, MIX, MIXH, (False, True, {17: {"12:15": bar}})),
                      recovered("carried", "101.50", rec + ["pc_carried"], sdv,
                                "Minute 12:15 is G-data and is recovered, so t-1 has one regular "
                                "bar. Every minute after it is G-notrade: SPEC 4.8 case 2 "
                                "carries its close, PC_raw = 101.50.")))
    fixture("B-44", "The previous session has no regular bar in the primary source; one minute "
            "is unknown, recovered, or contradicted", cases, [CODE_ABSENT],
            questions=["Case contradicted-earlier-minute. The recovered bar is not the last "
                       "regular bar. SPEC 4.8 'Order of testing' applies case 7 (pc_status = "
                       "recovered) 'to a last bar that is missing', so the fixture takes case 2 "
                       "on the table after recovery: pc_status = carried, with pc_carried and "
                       "recovered_second_source. The other reading is pc_status = recovered, "
                       "because the close used is a recovered one. PC_raw is the same."])


# ================================================================ B-45

def b45():
    cal, rs = Cal(17), []
    data = inp(cal, {2: "h105", 3: "h24", 10: "h105", 17: "L"})
    sig = avg(("0.01", 13), ("0.024", 1))
    sdv = sd(STD18)                               # closes of days 2 to 16
    win = cal.down((16, 3))
    for hist, n in ((3, 14), (2, 15), (1, 16)):
        for g in ALL:
            if g.b2 and n == 14:
                rs.append(R(g, run(g, cal, 17, 17, hist=hist), {
                    "status": "completed",
                    "sessions": {cal(17): ses(g, "warmup", A0, None, [],
                                              vol=("insufficient_history", None, None))},
                    "trades": [], "cell": cell("complete", 0, 0, 0, warm=1)},
                    "History starts 14 sessions before t0: 14 closes are held and 15 are needed. "
                    "t0 is a warm-up session, neither priced nor unpriced; no order."))
                rs[-1]["expect"]["cell"].pop("class")
                continue
            sh = shares(g, A0, sdv)
            t = L_trade(g, cal(17), sh)
            rs.append(R(g, run(g, cal, 17, 17, hist=hist), {
                "status": "completed",
                "sessions": {cal(17): ses(g, "priced", A0, t["net"], g.sx,
                                          vol=("complete", sdv, cal.down((16, 2))))},
                "trades": [t],
                "decisions": {cal(17): {"10:00": dec(g, "103", sig, HI, LO, vL("10:00"),
                                                     "complete", win, [], 0, "open_long")}},
                "cell": ONE},
                "History starts %d sessions before t0. The band window is the 14 sessions before "
                "t0 (days 16 to 3); day 3 has a move of 0.024: sigma = 0.011. %s. %s." % (
                    n, size_why(g, A0, sdv, sh), tw(t))))
        for c in FOUR:
            ch, first = Chain(c, cal), hist
            ch.sessions[cal(first)] = dict(FIRST)
            for k in range(first + 1, first + 14):
                ch.sessions[cal(k)] = skipped()
            if n == 14:                            # t0 is day 15 of the file
                lever, vol, src = 4.0 if c.b2 else 1.0, None, "unwritten"
                sg = dmean(("101", "100", 13))
            elif n == 15:                          # day 16
                ch.day(16, 4.0 if c.b2 else 1.0, src="unwritten", vol=None, pc=100.5)
                lever, vol, src = 4.0 if c.b2 else 1.0, None, "written"
                sg = dmean(("102.40", "100", 1), ("101", "100", 13))
            else:                                  # day 17
                ch.day(15, 4.0 if c.b2 else 1.0, src="unwritten", vol=None, pc=100.5)
                ch.day(16, 4.0 if c.b2 else 1.0, vol=None, pc=100.5)
                cl = {"B2-code-py": runs_of("100.50", "105", ("100.50", 7), "105", ("100.50", 5)),
                      "B2-code-matlab": runs_of("100.50", "105", ("100.50", 7), "105",
                                                ("100.50", 6))}.get(c.spec)
                vol = dsd(cl) if cl else None
                lever, src = 0.02 / vol if cl else 1.0, "written"
                sg = dmean(("102.40", "100", 1), ("101", "100", 13))
            ch.long(17, lever, src=src, vol=vol, pc=100.5)
            dd = {cal(17): {"10:00": cdec("103", sg, HI, LO, vL("10:00"), 1)}}
            rs.append(R(c, crun(cal, hist=hist), cexp(ch, dd),
                        "t0 is day %d of the file. The band has %s. %s %s." % (
                            n + 1, "13 observations, days 2 to 14 of the file; the move of its "
                            "first day, 0.024, is never computed: sigma = 0.01" if n == 14 else
                            "14 observations, calendar days 3 to 16: sigma = 0.011",
                            "" if not c.b2 else "The size is 4x: no volatility before day 17 of "
                            "the file." if n < 16 else "Volatility %s from %s." % (
                                s(vol, 9), "closes of file days 1 to 15" if c.py else
                                "closes of file days 1 to 16"), "; ".join(ch.words))))
    fixture("B-45", "The data file starts 14, 15 and 16 sessions before t0", [case(
        "starts", "t0 is day 17, a long day. No gap. Three starts of the history: day 3 (14 "
        "sessions before t0), day 2 (15) and day 1 (16).", data, rs)],
        questions=[CLASS_Q, LAB_Q,
                   "The class of a cell that holds warm-up sessions only is not stated (VAL 8.5: "
                   "'complete: no unpriced session'; INTERFACE 3.5 has no case for zero "
                   "sessions). The class is left out of the warm-up runs; the counts are "
                   "asserted."])


# ================================================================ B-46 and B-47

C46 = {1: "100.50", 2: "100.55", 3: "100.70", 4: "100.45", 5: "100.60", 6: "100.80", 7: "100.65",
       8: "100.50", 9: "100.75", 10: "100.90", 11: "100.70", 12: "100.55", 13: "100.60",
       14: "100.85", 15: "100.65", 16: "100.40", 17: "100.50"}


def b46_days(t):
    d = {k: {"use": "h", "bars": {"15:59": up_close(v)}} for k, v in C46.items()}
    d[18] = t
    return d


def b46():
    cal, cases = Cal(18, skip=("2099-01-19",)), []
    sdv = sd([C46[k] for k in range(3, 18)])
    lever = Decimal("0.02") / sdv
    win = cal.down((17, 4))
    for name, tpl, side in (("long", "L", 1), ("short", "S", -1)):
        rs = []
        for g, margin, cap in ((P2, None, "4"), (X2, "M-maint-ref", "4.00" if side == 1 else
                                                 "3.33"), (X2, "M-1x", "1.00")):
            sh = sh_cap(A0, cap)
            t = (L_trade if side == 1 else S_trade)(g, cal(18), sh)
            rs.append(R(g, run(g, cal, 18, 18, margin=margin), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], g.sx,
                                          vol=("complete", sdv, cal.down((17, 3))))},
                "trades": [t],
                "decisions": {cal(18): {"10:00": dec(
                    g, "103" if side == 1 else "97", S01, HI, LO,
                    (vL if side == 1 else vS)("10:00"), "complete", win, [], 0,
                    "open_long" if side == 1 else "open_short")}},
                "cell": ONE},
                "15 closes, days 3 to 17: 14 one-session returns, divisor 13, sd = %s in every "
                "file. 0.02/sd = %s is above every cap, so the lever is the cap, %s%s: "
                "floor(100000 x %s / 100) = %d. %s." % (
                    s(sdv, 10), s(lever, 4), cap, "" if margin is None else
                    " (%s, %s side)" % (margin, name), cap, sh, tw(t))))
        cases.append(case(name, "t is day 18, a %s day. The closes of t-15 to t-1 (days 3 to 17) "
                          "all differ from their neighbours. Weekends and the holiday 2099-01-19 "
                          "lie among them; the holiday is between day 10 and day 11." % name,
                          inp(cal, b46_days(tpl)), rs))
    fixture("B-46", "A complete volatility window across a weekend and a holiday; the leverage "
            "cap of each file", cases,
            [(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"], "The file reads no daily "
              "volatility and has no leverage term (SPEC 4.3, IC-31)."),
             (CODE, "The row names the files that follow SPEC 4.9. The code windows are B-40, "
              "B-41 and B-45.")],
            questions=["The row calls the list `vol_window_source_dates`; INTERFACE 3.1 calls it "
                       "`vol_dates`. The fixture uses the interface name. The 14 return "
                       "intervals have no output field; they are asserted through sigma_d."])


def b47():
    cal, cases = Cal(18, skip=("2099-01-19",)), []
    d = lambda k: cal(k)
    note = ("t is day 18; the 15 sessions of B-46 with no trade printed in t-4 (day 14, %s). "
            "Comparison table, text only. "
            "| V-consecutive (the engine) | V-span (unregistered; never an output) | "
            "|---|---| "
            "| Sessions read: t-15 to t-1, %s to %s | Closes read: t-16 to t-5, %s to %s, and "
            "t-3 to t-1, %s to %s | "
            "| t-4 (%s): absent_verified | t-4 passed over | "
            "| Intervals (t-5 -> t-4) and (t-4 -> t-3) cannot be formed | Interval (t-5 -> t-3), "
            "%s -> %s, which covers two sessions, and 13 one-session intervals | "
            "| undefined_market_fact; no sd; no share count | A figure from 14 intervals, one of "
            "them a two-session return |" % (
                d(14), d(3), d(17), d(2), d(13), d(15), d(17), d(14), d(13), d(15)))
    gaps = [(14, "09:30-15:59", "G-notrade")]
    for name, extra, what in (
            ("no-close", {}, note),
            ("changed-t-16", {2: {"use": "h", "bars": {"15:59": up_close("110.00")}}},
             "As no-close, with the last close of t-16 (day 2) at 110.00 instead of 100.55.")):
        days = b46_days("L")
        days[14] = None
        days.update(extra)
        rs = []
        for g in B2S:
            rs.append(vol_undefined_run(
                g, cal, 18, "The close of t-4 is one of the 15 and is absent on verified "
                "evidence: no sd, no share count, no trade, a priced zero." + (
                    " No close of t-16 is read: the output is that of case no-close."
                    if extra else "")))
            if g.exec:
                rs[-1]["run"]["margin"] = {"scenario": "M-maint-ref"}
                rs[-1]["expect"]["orders"] = []
        cases.append(case(name, what, inp(cal, days, gaps), rs))
    fixture("B-47", "V-consecutive with one close absent on verified evidence, beside what "
            "V-span would have read", cases,
            [(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"],
              "The file reads no daily volatility. Its output with such a session in the band "
              "window is stated in B-38."),
             (CODE, "vol_window_rule is a setting of B2-paper and the B2-exec files.")])


# ================================================================ B-49 to B-51

def b49():
    cal, cases = Cal(18, {15: "13:00"}), []
    sdv = sd(runs_of("105", ("100.50", 7), "105", ("100.50", 3), "101", ("100.50", 2)))
    vol = ("complete", sdv, cal.down((17, 3)))
    for name, side in (("long", 1), ("short", -1)):
        rs = strict_long_runs(cal, sdv, "t-3", late=("14:00", "14:30", "15:00", "15:30"),
                              side=side)
        v, px = (vL, "103") if side == 1 else (vS, "97")
        for g in ALL:
            sh = shares(g, A0, sdv)
            t = (L_trade if side == 1 else S_trade)(g, cal(18), sh)
            win, ps = cal.down((17, 16), (14, 3)), [[cal(15), "absent_calendar"]]
            rs.append(R(g, run(g, cal, 18, 18), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], g.sx, vol=vol)},
                "trades": [t],
                "decisions": {cal(18): {tau: dec(g, px, S01, HI, LO, v(tau), "substituted", win,
                                                 ps, side, "none") for tau in
                                        ("13:30", "14:00", "14:30", "15:00", "15:30")}},
                "cell": ONE},
                "W-substitute, the default: from 13:30 on the scan passes t-3 over and takes "
                "t-15. There is a band at every decision and neither flag. " + tw(t)))
        cases.append(case(name, "t is day 18, a %s day: a position is opened at the 10:00 "
                          "decision and is still open at 13:00. t-3 (day 15) closed at 13:00."
                          % name, inp(cal, {3: "h105", 11: "h105", 15: "hE",
                                            18: "L" if side == 1 else "S"}), rs))
    fixture("B-49", "W-strict: a position is open when the band becomes undefined after an "
            "early close in the window", cases, [(CODE, NO_WINDOW_RULE)])


GAP1129 = ([(15, "11:29", "G-halt")], [(15, "11:29:00", "11:30:00")])
MISS1129 = {"use": "h", "omit": ["11:29"]}


def b50():
    cal, cases, sdv = Cal(18), [], sd(STD18)
    vol, win = ("complete", sdv, cal.down((17, 3))), cal.down((17, 4))
    base = {3: "h105", 11: "h105", 15: MISS1129}
    EX = dict(STRICT, strict_undefined_action="exit")
    HO = dict(STRICT, strict_undefined_action="hold")

    # Open; price stays above the band.
    rs = []
    for g in ALL:
        sh = shares(g, A0, sdv)
        if g.exec:
            t1 = trade(g, cal(18), 1, sh, "10:01", "103.10", "11:31", "102.90", "signal", [CBU])
            t2 = trade(g, cal(18), 1, sh, "12:01", "103.20", "15:59", "104", "scheduled", g.sx)
        else:
            t1 = trade(g, cal(18), 1, sh, "09:59", "103", "11:29", "103", "signal", [CBU])
            t2 = trade(g, cal(18), 1, sh, "11:59", "103", "15:59", "104", "scheduled")
        rs.append(R(g, run(g, cal, 18, 18, EX), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, t1["net"] + t2["net"],
                                      [BUMF, CBU] + g.sx, vol=vol)},
            "trades": [t1, t2],
            "decisions": {cal(18): {
                "11:30": dec_none(g, "103", vL("11:30"), 1, "close", [BUMF, CBU]),
                "12:00": dec(g, "103", S01, HI, LO, vL("12:00"), "complete", win, [], 0,
                             "open_long"),
                "12:30": dec(g, "103", S01, HI, LO, vL("12:30"), "complete", win, [], 1,
                             "none")}}, "cell": ONE},
            "Closed at 11:30. At 12:00 the band is complete, UB 101.505, VWAP %s, p 103 above "
            "both: a new long from flat. %s. First %s. Second %s." % (
                s(vL("12:00")), size_why(g, A0, sdv, sh), tw(t1), tw(t2))))
        t = L_trade(g, cal(18), sh)
        rs.append(R(g, run(g, cal, 18, 18, HO), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF, HBU] + g.sx, vol=vol)},
            "trades": [t],
            "decisions": {cal(18): {
                "11:30": dec_none(g, "103", vL("11:30"), 1, "none", [BUMF, HBU]),
                "12:00": dec(g, "103", S01, HI, LO, vL("12:00"), "complete", win, [], 1,
                             "none")}}, "cell": ONE},
            "Unchanged at 11:30. At 12:00 the ordinary rule finds p = 103 above UB and VWAP: "
            "the position stands to the close. " + tw(t)))
    cases.append(case("open-above", "W-strict. t is day 18. Bar 11:29 of t-3 (day 15) is missing "
                      "with G-halt. A long opened at 10:00 is open at 11:30; at 12:00 p is above "
                      "the band and VWAP.", inp(cal, mix(base, {18: "L"}), *GAP1129), rs))

    # Open; at 12:00 the price is above the band and below VWAP.
    v12 = vw(("100", 29), ("103", 120), ("102", 1))
    v1230 = vw(("100", 29), ("103", 120), ("102", 30), ("100", 1))
    rs = []
    for g, reopen in ((P0, "b0"), (P1, "text"), (P2, "text"), (X1T, "text"), (X1C, "code"),
                      (X2T, "text"), (X2C, "code")):
        sh = shares(g, A0, sdv)
        e_in = ("10:01", "103.10") if g.exec else ("09:59", "103")
        t1 = trade(g, cal(18), 1, sh, *(e_in + (("11:31", "102.90") if g.exec else
                                                ("11:29", "103"))), xtype="signal", flags=[CBU])
        d1130 = dec_none(g, "103", vL("11:30"), 1, "close", [BUMF, CBU])

        def d(tau, p, v, pos, act):
            return dec(g, p, S01, HI, LO, v, "complete", win, [], pos, act)
        in2 = ("12:01", "102.20") if g.exec else ("11:59", "102")
        if reopen == "text":
            t2 = trade(g, cal(18), 1, sh, *(in2 + (("12:31", "99.90") if g.exec else
                                                   ("12:29", "100"))), xtype="signal")
            ts, d12 = [t1, t2], [d("12:00", "102", v12, 0, "open_long"),
                                 d("12:30", "100", v1230, 1, "close")]
            w = ("At 12:00 p = 102 is above UB = 101.505 and below VWAP = %s: the band-only entry "
                 "opens a long. At 12:30 p = 100 is below the stop, max(UB, VWAP) = %s: closed; "
                 "it is above LB = 99, so nothing opens" % (s(v12), s(v1230)))
        elif reopen == "code":
            ts, d12 = [t1], [d("12:00", "102", v12, 0, "none"), d("12:30", "100", v1230, 0,
                                                                  "none")]
            w = ("At 12:00 p = 102 is above UB = 101.505 and below VWAP = %s: the B1-code rule "
                 "gives 0 and the file stays flat" % s(v12))
        else:
            t2 = trade(g, cal(18), 1, sh, *(in2 + ("15:59", "100")), xtype="scheduled")
            ts, d12 = [t1, t2], [d("12:00", "102", v12, 0, "open_long"),
                                 d("12:30", "100", v1230, 1, "none")]
            w = ("At 12:00 p = 102 is above UB = 101.505: a new long. At 12:30 p = 100 is inside "
                 "the band and B0 keeps the position to the close")
        net = sum(t["net"] for t in ts)
        sched = g.sx if ts[-1]["exit_type"] == "scheduled" else []
        rs.append(R(g, run(g, cal, 18, 18, EX), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, net, [BUMF, CBU] + sched, vol=vol)},
            "trades": ts,
            "decisions": {cal(18): {"11:30": d1130, "12:00": d12[0], "12:30": d12[1]}},
            "cell": ONE},
            "exit: closed at 11:30. %s. %s. %s." % (w, size_why(g, A0, sdv, sh),
                                                    " / ".join(tw(t) for t in ts))))
        # hold
        if reopen == "b0":
            t = trade(g, cal(18), 1, sh, *(e_in + ("15:59", "100")), xtype="scheduled")
            d12 = [d("12:00", "102", v12, 1, "none"), d("12:30", "100", v1230, 1, "none")]
            w, fl = "B0 has no stop: the position stands to the close", g.sx
        else:
            t = trade(g, cal(18), 1, sh, *(e_in + in2), xtype="signal")
            d12 = [d("12:00", "102", v12, 1, "close"), d("12:30", "100", v1230, 0, "none")]
            w, fl = ("p = 102 is below VWAP = %s: closed at 12:00%s" % (
                s(v12), ", and not reopened at that decision (F-B4)" if reopen == "text" else
                " (the signal is 0)")), []
        rs.append(R(g, run(g, cal, 18, 18, HO), {
            "status": "completed",
            "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF, HBU] + fl, vol=vol)},
            "trades": [t],
            "decisions": {cal(18): {"11:30": dec_none(g, "103", vL("11:30"), 1, "none",
                                                      [BUMF, HBU]),
                                    "12:00": d12[0], "12:30": d12[1]}}, "cell": ONE},
            "hold: unchanged at 11:30; at 12:00 the ordinary check applies to the position "
            "held. %s. %s." % (w, tw(t))))
    cases.append(case("open-between", "As open-above, but at 12:00 p = 102 is above the upper "
                      "band and below VWAP, and at 12:30 p = 100. The three position rules "
                      "part.", inp(cal, mix(base, {18: "V2"}), *GAP1129), rs))

    # Flat at 11:30.
    v1130 = vw(("100", 119), ("103", 1))
    v12 = vw(("100", 119), ("103", 31))
    rs = []
    for ov, word in ((EX, "exit"), (HO, "hold")):
        for g in ALL:
            sh = shares(g, A0, sdv)
            if g.exec:
                t = trade(g, cal(18), 1, sh, "12:01", "103.20", "15:59", "104", "scheduled",
                          g.sx)
            else:
                t = trade(g, cal(18), 1, sh, "11:59", "103", "15:59", "104", "scheduled")
            rs.append(R(g, run(g, cal, 18, 18, ov), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF] + g.sx, vol=vol)},
                "trades": [t],
                "decisions": {cal(18): {
                    "11:30": dec_none(g, "103", v1130, 0, "none", [BUMF]),
                    "12:00": dec(g, "103", S01, HI, LO, v12, "complete", win, [], 0,
                                 "open_long")}}, "cell": ONE},
                "%s: flat at 11:30, no band, no order, the same under either setting. At 12:00 p "
                "= 103 is above UB = 101.505: long. %s. %s." % (
                    word, size_why(g, A0, sdv, sh), tw(t))))
    cases.append(case("flat", "As open-above, but the price is 100 until 11:28 and the file is "
                      "flat at 11:30.", inp(cal, mix(base, {18: "F12"}), *GAP1129), rs))
    fixture("B-50", "W-strict: one decision without a band, with a position open and flat",
            cases, [(CODE, NO_WINDOW_RULE)])


def b51():
    cal, cases, sdv = Cal(18), [], sd(STD18)
    vol, win = ("complete", sdv, cal.down((17, 3))), cal.down((17, 4))
    for name, tpl, p, v in (
            ("a", "G1a", "102", vw(("100", 29), ("103", 90), ("102", 1))),
            ("b", "G1b", "103", vw(("100", 29), ("103", 91)))):
        rs = []
        for g in (P1, P2, X1T, X2T):
            sh = shares(g, A0, sdv)
            if g.exec:
                t = trade(g, cal(18), 1, sh, "10:01", "103.10", "11:31", "100.10", "signal",
                          [CBU])
            else:
                t = trade(g, cal(18), 1, sh, "09:59", "103", "11:29", p, "signal", [CBU])
            rs.append(R(g, run(g, cal, 18, 18, dict(STRICT, strict_undefined_action="exit")), {
                "status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, t["net"], [BUMF, CBU], vol=vol)},
                "trades": [t],
                "decisions": {cal(18): {
                    "11:00": dec(g, "103", S01, HI, LO, vL("11:00"), "complete", win, [], 1,
                                 "none"),
                    "11:30": dec_none(g, p, v, 1, "close", [BUMF, CBU])}}, "cell": ONE},
                "p[11:30] = %s and VWAP = %s: p is %s VWAP. The band is undefined, so the "
                "position is closed whatever VWAP is. %s. %s." % (
                    p, s(v), "below" if name == "a" else "above", size_why(g, A0, sdv, sh),
                    tw(t))))
        cases.append(case(name, "W-strict, exit. t is day 18; bar 11:29 of t-3 (day 15) is "
                          "missing with G-halt. A long is open at 11:30 with p %s VWAP." % (
                              "below" if name == "a" else "above"),
                          inp(cal, {3: "h105", 11: "h105", 15: MISS1129, 18: tpl}, *GAP1129),
                          rs))
    fixture("B-51", "W-strict, the B1-paper rule, exit: the exit does not depend on VWAP", cases,
            [(["B0-paper", "B1-exec.code", "B2-exec.code"], "The row is about the B1-paper "
              "position rule, whose stop reads VWAP and which B1-paper, B2-paper and the .text "
              "files use. The exit of the other files at such a decision is in B-49 and B-50."),
             (CODE, NO_WINDOW_RULE)])


# ================================================================ B-52 to B-54, B-56

# Day 16 is an early close (long), day 17 a short day, day 18 a long day.
C52 = {1: runs_of("105", ("100.50", 7), "105", ("100.50", 3), "105", ("100.50", 2)),   # 1-15
       2: runs_of(("100.50", 7), "105", ("100.50", 3), "105", ("100.50", 2), "104"),   # 2-16
       3: runs_of(("100.50", 6), "105", ("100.50", 3), "105", ("100.50", 2), "104", "96")}
PC104, PC96 = ("last_bar", "104", "104"), ("last_bar", "96", "96")


def LE_trade(g, date, sh):
    if g.exec:
        return trade(g, date, 1, sh, "10:01", "103.10", "12:59", "104", "scheduled", g.sx)
    return trade(g, date, 1, sh, "09:59", "103", "12:59", "104", "scheduled")


def data52(cal, day18="L", day19=None, second=None):
    days = {1: "h105", 9: "h105", 13: "h105", 2: {"use": "h", "omit": ["14:29"]}, 16: "LE",
            17: "S", 18: day18}
    if day19:
        days[19] = day19
    return inp(cal, days, [(2, "14:29", "G-data")], (), second)


NOTE52 = ("Sessions 1, 2, 3 are days 16, 17, 18. Bar 14:29 of day 2 is missing with G-data. "
          "Session 1 closed at 13:00 and takes no 14:30 decision, so it does not read that "
          "observation. At the 14:30 decision of session 2 the scan passes session 1 over "
          "(absent_calendar) and its fourteenth slot is day 2: unresolved. The scan of session 3 "
          "fills its fourteenth slot with day 3 and never reaches day 2.")


def three_sessions(g, cal, second_open):
    """Sessions 1 and 2 of B-52: records, trades and the words for them."""
    n1 = shares(g, A0, sd(C52[1]))
    t1 = LE_trade(g, cal(16), n1)
    A2 = A0 + t1["net"]
    n2 = shares(g, A2, sd(C52[2]))
    t2 = S_open(g, cal(17), n2)
    ss = {cal(16): ses(g, "priced", A0, t1["net"], g.sx,
                       vol=("complete", sd(C52[1]), cal.down((15, 1)))),
          cal(17): ses(g, "unpriced", A2, None, [DQ], ["band_window"], pc=PC104,
                       vol=("complete", sd(C52[2]), cal.down((16, 2))))}
    d17 = {"10:00": dec(g, "97", avg(("0.03", 1), ("0.01", 13)), "104", "100", vS("10:00"),
                        "complete", cal.down((16, 3)), [], 0, "open_short"),
           "14:30": dec_unres(-1)}
    w = "Session 1: %s; %s. Session 2 reads %s: %s; %s." % (
        size_why(g, A0, sd(C52[1]), n1), tw(t1), s(A2), size_why(g, A2, sd(C52[2]), n2), tw(t2))
    return ss, [t1, t2], d17, w, A2


def d18_long(g, cal):
    s10, s13, s14 = (avg(("0.03", 2), ("0.01", 12)), avg(("0.04", 1), ("0.03", 1), ("0.01", 12)),
                     avg(("0.03", 1), ("0.01", 13)))
    return {"10:00": dec(g, "103", s10, "100", "96", vL("10:00"), "complete", cal.down((17, 4)),
                         [], 0, "open_long"),
            "13:00": dec(g, "103", s13, "100", "96", vL("13:00"), "complete", cal.down((17, 4)),
                         [], 1, "none"),
            "14:30": dec(g, "103", s14, "100", "96", vL("14:30"), "substituted",
                         cal.down((17, 17), (15, 3)), [[cal(16), "absent_calendar"]], 1, "none")}


def b52():
    cal = Cal(18, {16: "13:00"})
    rs = []
    for g in (P1, X1):
        ss, ts, d17, w, A2 = three_sessions(g, cal, True)
        t3 = L_trade(g, cal(18), None)
        ss[cal(18)] = ses(g, "unpriced", None, None, ["equity_unknown"] + g.sx, (), "unknown",
                          pc=PC96)
        rs.append(R(g, run(g, cal, 16, 18), {
            "status": "completed", "sessions": ss, "trades": ts + [t3],
            "decisions": {cal(17): d17, cal(18): d18_long(g, cal)},
            "cell": cell("incomplete", 3, 1, 2, own=[cal(17)], eq_only=[cal(18)],
                         eq_from=cal(18))},
            w + " Session 3 reads unknown equity: decisions, prices and the result per share "
            "are formed; there is no share count, no dollar result and no return. " + tw(t3)))
    fixture("B-52", "Equity after an unpriced session: B1 files",
            [case("three-sessions", NOTE52, data52(cal), rs)],
            [(["B0-paper"], "The row names B1-paper and the B1-exec files. B0-paper after an "
              "unpriced session is in B-33, B-36 and B-56."),
             (["B2-paper", "B2-exec.text", "B2-exec.code"], "The B2 files are B-53."),
             (CODE, NO_EQUITY_RULE)],
            questions=["The row asks for a session 2 with an unresolved band window and a "
                       "session 3 with complete inputs. One gap leaves 14 consecutive windows "
                       "unresolved, so two adjacent full sessions 1 and 2 cannot differ. The "
                       "fixture makes session 1 an early close, which SPEC 4.5 exempts (it takes "
                       "no 14:30 decision). Session 3 then has band_window_status = substituted "
                       "at 14:30, with every input formed. No rule is in doubt."])


def b53():
    cases = []
    cal = Cal(19, {16: "13:00"})
    rs = []
    for g in B2S:
        ss, ts, d17, w, A2 = three_sessions(g, cal, True)
        t3 = L_trade(g, cal(18), None)
        ss[cal(18)] = ses(g, "unpriced", None, None, ["equity_unknown"] + g.sx, (), "unknown",
                          pc=PC96, vol=("complete", sd(C52[3]), cal.down((17, 3))))
        rs.append(R(g, run(g, cal, 16, 18), {
            "status": "completed", "sessions": ss, "trades": ts + [t3],
            "decisions": {cal(17): d17, cal(18): d18_long(g, cal)},
            "cell": cell("incomplete", 3, 1, 2, own=[cal(17)], eq_only=[cal(18)],
                         eq_from=cal(18))},
            w + " Session 3: sd = %s is recorded, 0.02/sd = %s; no share count is formed from "
            "it. %s." % (s(sd(C52[3]), 9), s(Decimal("0.02") / sd(C52[3])), tw(t3))))
    cases.append(case("session-3-opens", NOTE52, data52(cal), rs))
    # Session 3 without a signal, session 4 a long day.
    closes4 = runs_of(("100.50", 5), "105", ("100.50", 3), "105", ("100.50", 2), "104", "96",
                      "100.50")
    rs = []
    for g in B2S:
        ss, ts, d17, w, A2 = three_sessions(g, cal, True)
        ss[cal(18)] = ses(g, "priced", None, 0, [], (), "unknown", pc=PC96,
                          vol=("complete", sd(C52[3]), cal.down((17, 3))))
        t4 = L_trade(g, cal(19), None)
        ss[cal(19)] = ses(g, "unpriced", None, None, ["equity_unknown"] + g.sx, (), "unknown",
                          vol=("complete", sd(closes4), cal.down((18, 4))))
        rs.append(R(g, run(g, cal, 16, 19), {
            "status": "completed", "sessions": ss, "trades": ts + [t4],
            "cell": cell("incomplete", 4, 2, 2, own=[cal(17)], eq_only=[cal(19)],
                         eq_from=cal(18))},
            w + " Session 3 has p = 101 at every decision, inside its bands (UB at least 100 x "
            "(1 + 0.16/14) = 101.142857): a zero whatever equity is, recorded, with "
            "equity_status = unknown. Session 4 still reads unknown and opens a long: unpriced. "
            + tw(t4)))
    cases.append(case("session-3-opens-none", NOTE52 + " Here session 3 has no signal, and "
                      "session 4 (day 19) is a long day.", data52(cal, "h", "L"), rs))
    fixture("B-53", "Equity after an unpriced session: B2 files", cases,
            [(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"], "The row names the B2 "
              "files. The B1 files are B-52."), (CODE, NO_EQUITY_RULE)],
            questions=["The row says that the leverage term is recorded in session 3. INTERFACE "
                       "has no field for it; sigma_d is asserted and the term is given in the "
                       "`why` text only."])


def b54():
    cases = []
    # (a) warm-up
    cal = Cal(16)
    data = inp(cal, {1: "h105", 9: "h105", 15: "L", 16: "S"})
    rs = []
    for g in B01:
        ss = {cal(k): ses(g, "warmup", A0, None, []) for k in (13, 14)}
        t = L_trade(g, cal(15), 1000)
        ss[cal(15)] = ses(g, "priced", A0, t["net"], g.sx)
        rs.append(R(g, run(g, cal, 13, 15), {
            "status": "completed", "sessions": ss, "trades": [t],
            "cell": cell("complete", 1, 1, 0, warm=2)},
            "Days 13 and 14 have 12 and 13 earlier sessions, 14 are needed: warm-up, no order, A "
            "unchanged. Day 15 reads A_0. " + tw(t)))
    c16 = runs_of("105", ("100.50", 7), "105", ("100.50", 5), "104")
    for g in B2S:
        ss = {cal(k): ses(g, "warmup", A0, None, [], vol=("insufficient_history", None, None))
              for k in (14, 15)}
        sh = shares(g, A0, sd(c16))
        t = S_trade(g, cal(16), sh)
        ss[cal(16)] = ses(g, "priced", A0, t["net"], g.sx, pc=PC104,
                          vol=("complete", sd(c16), cal.down((15, 1))))
        rs.append(R(g, run(g, cal, 14, 16), {
            "status": "completed", "sessions": ss, "trades": [t],
            "cell": cell("complete", 1, 1, 0, warm=2)},
            "Days 14 and 15 have 13 and 14 earlier sessions, 15 closes are needed: warm-up. Day "
            "15 has the prices of a long and sends no order. Day 16 reads A_0. %s. %s." % (
                size_why(g, A0, sd(c16), sh), tw(t))))
    cases.append(case("a", "Sessions 1 and 2 are warm-up sessions: days 13 and 14 for the B0 and "
                      "B1 files, days 14 and 15 for the B2 files.", data, rs))
    # (b) verified no-trade day, default settings
    cal = Cal(18)
    # Day 17 has the prices of a long and closes at 104; day 18 is a short day.
    data = inp(cal, {1: "h105", 9: "h105", 16: None, 17: "L", 18: "S"},
               [(16, "09:30-15:59", "G-halt")], [(16, "09:30:00", None)])
    rs = []
    for g in ALL:
        ss = {cal(16): ses(g, "priced", A0, 0, ["no_trade_opening_verified"], oday=None,
                           vol=("complete", sd(STD18), cal.down((15, 1)))),
              cal(17): ses(g, "priced", A0, 0, [NTP, NTV] if g.b2 else [NTP], pc=PC_NONE,
                           vol=("undefined_market_fact", None, None))}
        if g.b2:
            ss[cal(18)] = ses(g, "priced", A0, 0, [NTV], pc=PC104,
                              vol=("undefined_market_fact", None, None))
            ts, w = [], ("Session 3 reads A_0 with status known; its own volatility window holds "
                         "the same absent close, so it is a zero too.")
        else:
            t = S_trade(g, cal(18), 1000)
            ts = [t]
            ss[cal(18)] = ses(g, "priced", A0, t["net"], g.sx, pc=PC104)
            w = "Session 3 reads A_0 and trades. " + tw(t)
        rs.append(R(g, run(g, cal, 16, 18), {
            "status": "completed", "sessions": ss, "trades": ts,
            "cell": cell("complete", 3, 3, 0)},
            "Session 1 has no bar under a halt: no bar 09:30, a verified zero. Session 2 has no "
            "previous close on verified evidence: a priced zero that leaves A unchanged. " + w))
    cases.append(case("b", "Session 2 (day 17) is a verified no-trade day: session 1 (day 16) "
                      "had no print, under a halt record for the whole session.", data, rs))
    # (b) under pc_rule = strict, with a session 1 that moves equity
    day16 = {"use": "L", "segments": [["15:30", "15:58", "102.00", 1000]], "omit": ["15:59"]}
    data = inp(cal, {1: "h105", 9: "h105", 16: day16, 18: "L"}, [(16, "15:59", "G-notrade")])
    rs = []
    for g in ALL:
        n1 = shares(g, A0, sd(STD18))
        ent = ("10:01", "103.10") if g.exec else ("09:59", "103")
        t1 = trade(g, cal(16), 1, n1, *(ent + ("15:58", "102", "scheduled",
                                               ["scheduled_exit_carried"], COND)))
        A2 = A0 + t1["net"]
        ss = {cal(16): ses(g, "priced", A0, t1["net"], ["scheduled_exit_carried"],
                           vol=("complete", sd(STD18), cal.down((15, 1)))),
              cal(17): ses(g, "priced", A2, 0, [NTP, NTV] if g.b2 else [NTP], pc=PC_NONE,
                           vol=("undefined_market_fact", None, None))}
        if g.b2:
            ss[cal(18)] = ses(g, "priced", A2, 0, [NTV],
                              vol=("undefined_market_fact", None, None))
            ts, w = [t1], "Session 3 reads the same A, status known; its volatility is undefined."
        else:
            n3 = sh_full(A2)
            t3 = L_trade(g, cal(18), n3)
            ts = [t1, t3]
            ss[cal(18)] = ses(g, "priced", A2, t3["net"], g.sx)
            w = "Session 3 reads the same A: %s; %s." % (size_why(g, A2, None, n3), tw(t3))
        rs.append(R(g, run(g, cal, 16, 18, {"pc_rule": "strict"}), {
            "status": "completed", "sessions": ss, "trades": ts,
            "cell": cell("complete", 3, 3, 0)},
            "pc_rule = strict. Session 1 trades and leaves at the close of 15:58, 102: %s. Its "
            "last bar is missing on verified evidence, so session 2 has no previous close: "
            "zero, A unchanged at %s. %s" % (tw(t1), s(A2), w)))
    cases.append(case("b-strict", "pc_rule = strict. Session 1 (day 16) trades; its last regular "
                      "bar is missing with G-notrade. Session 2 (day 17) is a verified no-trade "
                      "day and session 3 (day 18) has a signal. Equity has moved away from A_0 "
                      "before session 2.", data, rs))
    # (c) no signal
    data = inp(cal, {1: "h105", 9: "h105", 16: "L", 18: "L"})
    c17 = runs_of(("100.50", 7), "105", ("100.50", 6), "104")
    c18 = runs_of(("100.50", 6), "105", ("100.50", 6), "104", "100.50")
    rs = []
    for g in ALL:
        n1 = shares(g, A0, sd(STD18))
        t1 = L_trade(g, cal(16), n1)
        A2 = A0 + t1["net"]
        n3 = shares(g, A2, sd(c18))
        t3 = L_trade(g, cal(18), n3)
        ss = {cal(16): ses(g, "priced", A0, t1["net"], g.sx,
                           vol=("complete", sd(STD18), cal.down((15, 1)))),
              cal(17): ses(g, "priced", A2, 0, [], pc=PC104,
                           vol=("complete", sd(c17), cal.down((16, 2)))),
              cal(18): ses(g, "priced", A2, t3["net"], g.sx,
                           vol=("complete", sd(c18), cal.down((17, 3))))}
        rs.append(R(g, run(g, cal, 16, 18), {
            "status": "completed", "sessions": ss, "trades": [t1, t3],
            "cell": cell("complete", 3, 3, 0)},
            "Session 1: %s. Session 2 has p = 101 against UB = 104 x (1 + 0.16/14): no signal, "
            "zero, A stays %s. Session 3: %s; %s." % (
                tw(t1), s(A2), size_why(g, A2, sd(c18), n3), tw(t3))))
    cases.append(case("c", "Session 1 (day 16) trades, session 2 (day 17) has no signal, session "
                      "3 (day 18) has a signal.", data, rs))
    fixture("B-54", "Sessions that leave equity known: warm-up, a verified no-trade day, a day "
            "without a signal", cases, [(CODE, NO_EQUITY_RULE)])


def b56():
    cases = []
    cal = Cal(18)
    miss = {"use": "S", "omit": ["11:15"]}
    days = {1: "h105", 9: "h105", 13: "h105", 16: "L", 17: miss, 18: "L"}
    gap = [(17, "11:15", "G-data")]
    v = vw(("100", 29), ("97", 90), ("97", 1, 5000))
    s17, s18 = avg(("0.03", 1), ("0.01", 13)), avg(("0.03", 2), ("0.01", 12))

    def d17(g, vwap):
        return dec(g, "97", s17, "104", "100", vwap, "complete", cal.down((16, 3)), [], -1,
                   "none")

    def d18(g):
        return {"10:00": dec(g, "103", s18, "100", "96", vL("10:00"), "complete",
                             cal.down((17, 4)), [], 0, "open_long")}

    def first(g):
        n = shares(g, A0, sd(C52[1]))
        t = L_trade(g, cal(16), n)
        return t, ses(g, "priced", A0, t["net"], g.sx,
                      vol=("complete", sd(C52[1]), cal.down((15, 1))))
    V2 = ("complete", sd(C52[2]), cal.down((16, 2)))
    V3 = ("complete", sd(C52[3]), cal.down((17, 3)))
    rs = []
    for g in (P1, P2, X1, X2):
        t1, s1 = first(g)
        A2 = A0 + t1["net"]
        n2 = shares(g, A2, sd(C52[2]))
        t2 = S_trade(g, cal(17), n2)
        A3 = A2 + t2["net"]
        n3 = shares(g, A3, sd(C52[3]))
        t3 = L_trade(g, cal(18), n3)
        rs.append(R(g, run(g, cal, 16, 18), {
            "status": "completed",
            "sessions": {cal(16): s1,
                         cal(17): ses(g, "priced", A2, t2["net"],
                                      ["recovered_second_source"] + g.sx, pc=PC104, vol=V2),
                         cal(18): ses(g, "priced", A3, t3["net"], g.sx, pc=PC96, vol=V3)},
            "trades": [t1, t2, t3],
            "decisions": {cal(17): {"11:30": d17(g, v)}, cal(18): d18(g)},
            "cell": cell("complete_recovered", 3, 3, 0, rec=[cal(17)])},
            "As A-46. The recovered bar 11:15 (97.00, volume 5000) enters VWAP at 11:30 = %s. "
            "Session 1: %s. Session 2 reads %s: %s. Session 3 reads %s: %s; %s." % (
                s(v), tw(t1), s(A2), tw(t2), s(A3), size_why(g, A3, sd(C52[3]), n3), tw(t3))))
    cases.append(case("recovered", "Sessions 1, 2, 3 are days 16, 17, 18. Bar 11:15 of session 2 "
                      "is missing with G-data while a short is open, and is present in an "
                      "unadjusted second source with a convention proof.",
                      inp(cal, days, gap, (), (False, True, {17: {"11:15": [
                          "97.00", "97.00", "97.00", "97.00", 5000]}})), rs))
    rs = []
    for g in (P1, P2, X1, X2):
        t1, s1 = first(g)
        for eq in ("fre", "compound"):
            A2 = A0 if eq == "fre" else A0 + t1["net"]
            n2 = shares(g, A2, sd(C52[2]))
            t2 = S_open(g, cal(17), n2)
            ss = {cal(16): s1,
                  cal(17): ses(g, "unpriced", A2, None, [DQ], ["vwap_input"], pc=PC104, vol=V2)}
            dd = {cal(17): {"11:30": dec_unres(-1, None)}, cal(18): d18(g)}
            if eq == "fre":
                n3 = shares(g, A0, sd(C52[3]))
                t3 = L_trade(g, cal(18), n3)
                ss[cal(18)] = ses(g, "priced", A0, t3["net"], g.sx, pc=PC96, vol=V3)
                cl = cell("incomplete", 3, 2, 1, own=[cal(17)])
                w = ("As A-47, equity_rule = fre: every session is sized from A_ref = 100000. "
                     "Session 1: %s. Session 2: VWAP is unknown from 11:15, no return. Session 3: "
                     "%s; %s." % (tw(t1), size_why(g, A0, sd(C52[3]), n3), tw(t3)))
            else:
                t3 = L_trade(g, cal(18), None)
                ss[cal(18)] = ses(g, "unpriced", None, None, ["equity_unknown"] + g.sx, (),
                                  "unknown", pc=PC96, vol=V3)
                cl = cell("incomplete", 3, 1, 2, own=[cal(17)], eq_only=[cal(18)],
                          eq_from=cal(18))
                w = ("The same input in the compounding file, for contrast: session 2 reads %s, "
                     "session 3 reads unknown." % s(A2))
            rs.append(R(g, run(g, cal, 16, 18, {"equity_rule": "fre"} if eq == "fre" else None),
                        {"status": "completed", "sessions": ss, "trades": [t1, t2, t3],
                         "decisions": dd, "cell": cl}, w))
    cases.append(case("fre", "The same three sessions without a second source, run as the "
                      "companion fre (a defined alternative, unregistered) and as the "
                      "compounding file.", inp(cal, days, gap), rs))

    # B0 reads no VWAP: for it session 2 is unpriced through the band window, as in B-52.
    cal2 = Cal(18, {16: "13:00"})
    sec = (False, True, {2: {"14:29": up_close("102.40")}})
    g = P0
    t1 = LE_trade(g, cal2(16), 1000)
    A2 = A0 + t1["net"]
    t2 = S_trade(g, cal2(17), sh_full(A2))
    A3 = A2 + t2["net"]
    t3 = L_trade(g, cal2(18), sh_full(A3))
    s1 = ses(g, "priced", A0, t1["net"], [])
    sig = avg(("0.01", 13), ("0.024", 1))
    rs = [R(g, run(g, cal2, 16, 18), {
        "status": "completed",
        "sessions": {cal2(16): s1,
                     cal2(17): ses(g, "priced", A2, t2["net"], ["recovered_second_source"],
                                   pc=PC104),
                     cal2(18): ses(g, "priced", A3, t3["net"], [], pc=PC96)},
        "trades": [t1, t2, t3],
        "decisions": {cal2(17): {"14:30": dec(g, "97", sig, "104", "100", None, "substituted",
                                              cal2.down((15, 2)),
                                              [[cal2(16), "absent_calendar"]], -1, "none")}},
        "cell": cell("complete_recovered", 3, 3, 0, rec=[cal2(17)])},
        "As A-46 for a file that reads no VWAP. The bar that leaves session 2 unpriced in B-52, "
        "14:29 of day 2, is recovered at 102.40 and takes the fourteenth slot: sigma 0.011, LB "
        "98.9, p 97. Session 1: %s. Session 2 reads %s: %s. Session 3 reads %s: %s." % (
            tw(t1), s(A2), tw(t2), s(A3), tw(t3)))]
    cases.append(case("recovered-B0", NOTE52 + " Here the bar is present in an unadjusted second "
                      "source with a convention proof.", data52(cal2, second=sec), rs))
    t3 = L_trade(g, cal2(18), 1000)
    rs = [R(g, run(g, cal2, 16, 18, {"equity_rule": "fre"}), {
        "status": "completed",
        "sessions": {cal2(16): s1,
                     cal2(17): ses(g, "unpriced", A0, None, [DQ], ["band_window"], pc=PC104),
                     cal2(18): ses(g, "priced", A0, t3["net"], [], pc=PC96)},
        "trades": [t1, S_open(g, cal2(17), 1000), t3],
        "decisions": {cal2(17): {"14:30": dec_unres(-1)}},
        "cell": cell("incomplete", 3, 2, 1, own=[cal2(17)])},
        "As A-47: sessions 1 and 3 are sized from A_ref = 100000 and priced; session 2 has no "
        "recorded return. %s / %s." % (tw(t1), tw(t3)))]
    cases.append(case("fre-B0", NOTE52 + " Run as the companion fre.", data52(cal2), rs))
    fixture("B-56", "As A-46 and A-47, for Strategy B: the missing bar is recovered; fixed "
            "reference equity", cases, [(CODE, NO_EQUITY_RULE)],
            questions=["A-47 also says that the fre run has its own trial-ledger row, class "
                       "`sensitivity`, and that no figure of it enters the compounding file's "
                       "cell. The run output has no field for either; both are left to the "
                       "trial-ledger schema and are not asserted.",
                       "At a decision whose VWAP is unknown, INTERFACE 3.3 makes p, sigma, UB, "
                       "LB and vwap null and does not say whether band_window_status, "
                       "window_dates and passed_over are still given (IC-15 tests VWAP before "
                       "the band). They are left out of that record."])


# ================================================================ B-55 and B-58 to B-63: code files

L18_1115 = {"use": "S", "omit": ["11:15"]}


def lever_of(c, vols, k):
    """The lever of a processed day from a stated volatility: 1 for B1; the cap where the
    listing holds none; else 0.02 over the stated figure."""
    if not c.b2:
        return 1.0, None
    v = vols[k]
    return (4.0, None) if v is None else (0.02 / v, v)


def b55():
    cases = []
    cal = Cal(19)
    data = inp(cal, {5: "h105", 11: "h105", 17: "L", 18: L18_1115, 19: "L"},
               [(18, "11:15", "G-data")])
    base = runs_of(("100.50", 4), "105", ("100.50", 5), "105", ("100.50", 5), "104", "96")
    rs = []
    for c in FOUR:
        hi = {17: 15, 18: 16, 19: 17} if c.py else {17: 16, 18: 17, 19: 18}
        vols = {15: None, 16: None}
        vols.update({k: dsd(base[k - 17:hi[k]]) for k in (17, 18, 19)})
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        for k in range(2, 15):
            ch.sessions[cal(k)] = skipped()
        for k in (15, 16):
            lv, v = lever_of(c, vols, k)
            ch.day(k, lv, vol=v, pc=100.5, src="unwritten" if k == 15 else "written")
        lv, v = lever_of(c, vols, 17)
        ch.long(17, lv, vol=v, pc=100.5)
        lv, v = lever_of(c, vols, 18)
        ch.short(18, lv, vol=v, pc=104.0, status="unresolved", labels=[L_UNRES])
        lv, v = lever_of(c, vols, 19)
        ch.long(19, lv, vol=v, pc=96.0, labels=[L_EQ])
        rs.append(R(c, crun(cal), cexp(ch, incomplete=True),
                    "Sessions 1, 2, 3 are days 17, 18, 19. Minute 11:15 of day 18 is unknown: "
                    "day 18 is unresolved. It is not a decision bar, so no window of day 19 "
                    "reads it: day 19 is resolved. Day 19 is sized from the equity day 18 wrote. "
                    + "; ".join(ch.words) + "."))
    cases.append(case("unresolved-then-resolved", "Session 2 (day 18) has a minute, 11:15, "
                      "missing with G-data; session 3 is day 19.", data, rs))
    cal = Cal(17)
    data = inp(cal, {5: "h105", 11: "h105", 15: "L", 16: "S", 17: "L"})
    rs = []
    for c in FOUR:
        cl = runs_of(("100.50", 4), "105", ("100.50", 5), "105", ("100.50", 3), "104", "96")
        vols = {15: None, 16: None, 17: dsd(cl[:15] if c.py else cl[:16])}
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        for k in range(2, 15):
            ch.sessions[cal(k)] = skipped()
        lv, v = lever_of(c, vols, 15)
        ch.long(15, lv, vol=v, pc=100.5, src="unwritten")
        lv, v = lever_of(c, vols, 16)
        ch.short(16, lv, vol=v, pc=104.0)
        lv, v = lever_of(c, vols, 17)
        ch.long(17, lv, vol=v, pc=96.0)
        rs.append(R(c, crun(cal), cexp(ch),
                    "Days 2 to 14 are skipped and keep a missing return and 100000. Day 15 reads "
                    "row 14, never written. %s%s." % (
                        "Days 15 and 16 have no volatility: 4x. Day 17: %s from the closes of "
                        "days 1 to %d. " % (s(vols[17], 9), 15 if c.py else 16) if c.b2 else "",
                        "; ".join(ch.words))))
    cases.append(case("complete-17-days", "A complete file of 17 days; days 15, 16 and 17 trade.",
                      data, rs))
    fixture("B-55", "Code files: equity after an unresolved session; the first 17 days of a "
            "complete file", cases,
            [(PAPER + EXEC, "The row is about code files. Paper and -exec files after an "
              "unpriced session are B-52 and B-53.")],
            ["The clause 'for every other purpose rules 3 and 4 of SPEC 0.3 apply to it' rests "
             "on F-B12 and is not written."], [CLASS_Q, LAB_Q])


# Closes of the file of B-58, days 1 to 20; day 18 as the listing reads it.
def closes58(c18):
    return runs_of(("100.50", 4), "105", ("100.50", 5), "105", ("100.50", 3), "104", "96", "104",
                   c18, "104", "96")


def days58(day18):
    d = {k: {"use": "h", "omit": ["12:49"]} for k in (3, 4, 6)}
    d[5] = {"use": "h105", "omit": ["12:49"]}
    d.update({11: "h105", 15: "L", 16: "S", 17: "L", 18: day18, 19: "L", 20: "S"})
    return d


GAPS58 = [(k, "12:49", "G-notrade") for k in (3, 4, 5, 6)]
ONE_BAR = {"segments": [["12:49", "12:49", "100.00", 1000]]}
LATE_DAY = {"segments": [["12:49", "12:58", "100.00", 1000], ["12:59", "15:59", "97.00", 1000]],
            "bars": {"15:59": ["97.00", "97.00", "96.00", "96.00", 1000]}}


def file_i(cal):
    return inp(cal, days58(ONE_BAR), GAPS58 + [(18, "09:30-12:48", "G-halt"),
                                               (18, "12:50-15:59", "G-halt")],
               [(18, "09:30:00", "12:49:00"), (18, "12:50:00", None)])


def file_ii(cal):
    return inp(cal, days58(LATE_DAY), GAPS58 + [(18, "09:30-12:48", "G-halt")],
               [(18, "09:30:00", "12:49:00")])


def table58(c, cal, c18, skip18=True):
    """Days 1 to 20 of the file of B-58 or of file (ii) of B-59."""
    cl = closes58(c18)
    n = {17: (0, 15 if c.py else 16), 18: (1, 16 if c.py else 17), 19: (2, 17 if c.py else 18),
         20: (3, 18 if c.py else 19)}
    vols = {15: None, 16: None}
    vols.update({k: dsd(cl[a:b]) for k, (a, b) in n.items()})
    ch = Chain(c, cal)
    ch.sessions[cal(1)] = dict(FIRST)
    for k in range(2, 15):
        ch.sessions[cal(k)] = skipped()
    lv, v = lever_of(c, vols, 15)
    ch.long(15, lv, vol=v, pc=100.5, src="unwritten")
    lv, v = lever_of(c, vols, 16)
    ch.short(16, lv, vol=v, pc=104.0)
    lv, v = lever_of(c, vols, 17)
    ch.long(17, lv, vol=v, pc=96.0)
    e17 = ch.aum
    if skip18:
        ch.sessions[cal(18)] = skipped(spy_dvol=vols[18] if c.b2 else None)
        ch.aum, lab, src = 100000.0, [L_RESTART], "unwritten"
    else:
        lv, v = lever_of(c, vols, 18)
        ch.short(18, lv, ebar="12:59", vol=v, pc=104.0)
        lab, src = [], "written"
    lv, v = lever_of(c, vols, 19)
    ch.long(19, lv, vol=v, pc=float(c18), src=src, labels=lab)
    lv, v = lever_of(c, vols, 20)
    ch.short(20, lv, vol=v, pc=104.0, labels=lab)
    return ch, e17


def dec58(cal, hi19, lo19):
    """Decisions of days 17 and 19 that show the windows. Day 19 at 10:00 reads days 17 to 4:
    day 18 has no row at 09:59 in either file."""
    m = dmean(("101", "100", 11), ("103", "100", 1), ("97", "100", 1), ("103", "100", 1))
    return {cal(19): {"10:00": cdec("103", m, hi19, lo19, vL("10:00"), 1)}}


WHY58 = ("Rows 1 to 14 and row 18 are never written and hold a missing return and 100000. E17 = "
         "%s in row 17, and day 19 reads row 18: 100000. %s.")
NOTE_I = ("A file of 20 days. Bar 12:49 is absent on days 3 to 6 (G-notrade). Day 18 holds one "
          "bar, 12:49, with a halt record on each side of it. Every other day is whole. Days 15 "
          "to 17, 19 and 20 trade.")
NOTE_II = ("The file of B-58, except that day 18 has every bar from 12:49 to 15:59 and none "
           "before 12:49, under a halt record. Day 18 opens at 100.00 and falls to 97.00 at "
           "12:59.")
NOTE_III = ("A complete file of 17 days, except that bar 09:30 of day 7 is absent (G-notrade). "
            "Days 15, 16 and 17 have the prices of a trade.")
PAPER_NA = (PAPER + EXEC, "The row is about the literal arithmetic of the code files. SPEC 0.3 "
            "gives the rule for paper and -exec files: B-52 to B-54.")
DAY1_Q = ("The row says that literal_input_status is `resolved` on every day. IC-41 and INTERFACE "
          "3.1 give the first day of the file no status (null). The fixture follows IC-41 for "
          "day 1 and the row for days 2 to 20.")


def case_i(name, cs):
    cal, rs = Cal(20), []
    for c in cs:
        ch, e17 = table58(c, cal, "100")
        rs.append(R(c, crun(cal), cexp(ch, dec58(cal, "100", "100")),
                    ("Day 18's one row, 12:49, has 13 earlier rows (days 1, 2 and 7 to 17). "
                     + ("Day 1 holds no move, so 12 do; 13 are needed: every sigma_open of the "
                        "day is missing and Python skips it. " if c.py else
                        "It is the 14th row at its minute and the first row of the day: its "
                        "sigma_open is missing and MATLAB skips the day. ")
                     + WHY58 % (s(e17, 4), "; ".join(ch.words)))))
    return case(name, NOTE_I, file_i(cal), rs)


def case_ii(name, cs):
    cal, rs = Cal(20), []
    for c in cs:
        ch, e17 = table58(c, cal, "96", skip18=not c.py)
        dd = dec58(cal, "100", "96")
        if c.py:
            m = dmean(("101", "100", 11), ("103", "100", 1), ("97", "100", 1), ("103", "100", 1))
            dd[cal(18)] = {"13:00": cdec("97", m, "104", "100", vw(("100", 10), ("97", 1)), -1)}
            w = ("Python skips a day only when every sigma_open is missing. On day 18 it is "
                 "missing at 12:49 alone: the day is processed, with no position until the 12:59 "
                 "row. The day's open is that of its first bar, 12:49. Row 18 is row 17, %s, "
                 "plus the day's net, and day 19 reads it. %s." % (
                     s(e17, 4), "; ".join(ch.words)))
        else:
            w = ("MATLAB tests the first row only. Day 18's first row, 12:49, is the 14th at its "
                 "minute: no sigma_open, and the day is skipped whatever its later rows hold. "
                 + WHY58 % (s(e17, 4), "; ".join(ch.words)))
        rs.append(R(c, crun(cal), cexp(ch, dd), w))
    return case(name, NOTE_II, file_ii(cal), rs)


def case_iii(name, cs):
    cal, rs = Cal(17), []
    cl = runs_of(("100.50", 4), "105", ("100.50", 5), "105", ("100.50", 3), "104", "96")
    for c in cs:
        vols = {15: None, 16: None, 17: dsd(cl[:15] if c.py else cl[:16])}
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        for k in range(2, 15):
            ch.sessions[cal(k)] = skipped()
        if c.py:
            lv, v = lever_of(c, vols, 15)
            ch.long(15, lv, vol=v, pc=100.5, src="unwritten")
        else:
            ch.sessions[cal(15)] = skipped(spy_dvol=None)
        lv, v = lever_of(c, vols, 16)
        ch.short(16, lv, vol=v, pc=104.0, src="written" if c.py else "unwritten")
        lv, v = lever_of(c, vols, 17)
        ch.long(17, lv, vol=v, pc=96.0)
        m = dmean(("101", "100", 13), ("103", "100", 1))
        dd = {cal(16): {"10:00": cdec("97", m, "104", "100", vS("10:00"), -1)}}
        rs.append(R(c, crun(cal), cexp(ch, dd), (
            "On day 15 the 09:30 row is the 14th at its minute, day 7 having none. " + (
                "Python has a sigma_open at the other minutes and processes day 15; the signal "
                "is zero at 09:30, which is not a decision row." if c.py else
                "MATLAB finds the first row's sigma_open missing and skips day 15. Day 16 is "
                "the first processed day and reads row 15, never written: 100000. No processed "
                "day lies before the skipped one, so no label.") + " " +
            "; ".join(ch.words) + ".")))
    data = inp(cal, {5: "h105", 7: {"use": "h", "omit": ["09:30"]}, 11: "h105", 15: "L", 16: "S",
                     17: "L"}, [(7, "09:30", "G-notrade")])
    return case(name, NOTE_III, data, rs)


def b58():
    fixture("B-58", "Python code files: a day skipped after the first processed day",
            [case_i("skipped-day-18", [B1PY, B2PY])],
            [PAPER_NA, (["B1-code-matlab", "B2-code-matlab"], "The same file under MATLAB is "
                        "B-59 (i).")], questions=[CLASS_Q, LAB_Q, DAY1_Q])


def b59():
    fixture("B-59", "MATLAB code files: the skip test reads the first row only",
            [case_i("i", [B1ML, B2ML]), case_ii("ii", FOUR), case_iii("iii", FOUR)],
            [PAPER_NA], questions=[CLASS_Q, LAB_Q])


def case60(name, cs):
    cal, rs = Cal(20), []
    cl = runs_of(("100.50", 4), "105", ("100.50", 5), "105", ("100.50", 3), "104", "96", "104",
                 "96", "104")
    data = inp(cal, {5: "h105", 11: "h105", 15: "L", 16: "S", 17: "L", 18: L18_1115, 19: "L",
                     20: "S"}, [(18, "11:15", "G-data")])
    for c in cs:
        n = {17: (0, 15 if c.py else 16), 18: (1, 16 if c.py else 17),
             19: (2, 17 if c.py else 18), 20: (3, 18 if c.py else 19)}
        vols = {15: None, 16: None}
        vols.update({k: dsd(cl[a:b]) for k, (a, b) in n.items()})
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        for k in range(2, 15):
            ch.sessions[cal(k)] = skipped()
        plan = {15: ("long", 100.5, "resolved", []), 16: ("short", 104.0, "resolved", []),
                17: ("long", 96.0, "resolved", []),
                18: ("short", 104.0, "unresolved", [L_UNRES]),
                19: ("long", 96.0, "resolved", [L_EQ]), 20: ("short", 104.0, "resolved", [L_EQ])}
        e17 = None
        for k, (kind, pc, st, lab) in plan.items():
            lv, v = lever_of(c, vols, k)
            getattr(ch, kind)(k, lv, vol=v, pc=pc, status=st, labels=lab,
                              src="unwritten" if k == 15 else "written")
            if k == 17:
                e17 = ch.aum
        v18 = vw(("100", 29), ("97", 90))
        m = dmean(("101", "100", 11), ("103", "100", 1), ("97", "100", 1), ("103", "100", 1))
        dd = {cal(18): {"11:30": cdec("97", m, "104", "100", v18, -1)}}
        rs.append(R(c, crun(cal), cexp(ch, dd, True),
                    "Day 18 lacks minute 11:15, G-data: unresolved. It has a sigma_open on %s, so "
                    "it is processed. Row 18 holds E17 = %s plus the day's net, its return is "
                    "that net over E17, and day 19 reads it. VWAP at 11:30 runs over the 119 "
                    "rows present. %s." % (
                        "its rows" if c.py else "its first row", s(e17, 4),
                        "; ".join(ch.words))))
    return case(name, "A file of 20 days. Days 15 to 20 trade. Bar 11:15 of day 18 is missing "
                "with G-data; there is no other gap.", data, rs)


def b60():
    fixture("B-60", "Python code files: an unresolved day is processed and writes its row",
            [case60("unresolved-day-18", [B1PY, B2PY])],
            [PAPER_NA, (["B1-code-matlab", "B2-code-matlab"], "The same file under MATLAB is "
                        "B-61.")], questions=[CLASS_Q, LAB_Q])


def b61():
    fixture("B-61", "MATLAB code files: an unresolved day is processed and writes its row",
            [case60("unresolved-day-18", [B1ML, B2ML])],
            [PAPER_NA, (["B1-code-py", "B2-code-py"], "The same file under Python is B-60.")],
            questions=[CLASS_Q, LAB_Q])


def case62(name, what, gaps, un, cs):
    cal, rs = Cal(35), []
    data = inp(cal, {4: "h24", 5: "h105", 11: "h105", 15: "L", 16: "S", 17: "L", 18: None,
                     19: "S", 20: "L", 24: "h105"}, gaps)
    close = dict((k, "100.50") for k in range(1, 36))
    close.update({5: "105", 11: "105", 15: "104", 16: "96", 17: "104", 19: "96", 20: "104",
                  24: "105"})
    reads = {"B2-code-matlab": {17: list(range(1, 17)), 19: list(range(2, 18)),
                                20: list(range(3, 18)) + [19], 21: list(range(4, 18)) + [19, 20],
                                34: [17] + list(range(19, 34)), 35: list(range(19, 35))},
             "B2-code-py": {17: list(range(1, 16)), 19: list(range(2, 17)),
                            20: list(range(3, 18)), 21: list(range(4, 18)) + [19],
                            34: [17] + list(range(19, 33)), 35: list(range(19, 34))}}
    for c in cs:
        ch = Chain(c, cal)
        ch.sessions[cal(1)] = dict(FIRST)
        for k in range(2, 15):
            ch.sessions[cal(k)] = skipped()
        last_un, e17 = (34 if c.b2 else 32), None
        for k in [15, 16, 17] + list(range(19, 36)):
            bad = un and 19 <= k <= last_un
            lab = ([L_UNRES] if bad else []) + ([L_EQ] if un and k >= 20 else [])
            rd = reads.get(c.spec, {}).get(k)
            vols = {k: dsd([close[i] for i in rd]) if rd else None}
            if c.b2 and k > 17 and not rd:
                ch.sessions[cal(k)] = {
                    "literal_row": "processed", "literal_input_status":
                    "unresolved" if bad else "resolved", "literal_aum_source": "written",
                    "aum_read": ch.aum, "orders": 0, "net": 0, "ret": 0, "aum": ch.aum,
                    "labels": sorted(lab), "flags": [LIU] if bad else []}
                continue
            lv, v = lever_of(c, vols, k)
            kw = dict(vol=v, pc=float(close[17 if k == 19 else k - 1]), labels=lab,
                      status="unresolved" if bad else "resolved",
                      src="unwritten" if k == 15 else "written")
            (ch.long if k in (15, 17, 20) else ch.short if k in (16, 19) else ch.day)(
                k, lv, **kw)
            if k == 17:
                e17 = ch.aum
        ch.sessions[cal(18)] = absent("unresolved" if un else "resolved")
        ch.sessions = dict(sorted(ch.sessions.items()))
        m = dmean(("102.40", "100", 1), ("101", "100", 10), ("103", "100", 1), ("97", "100", 1),
                  ("103", "100", 1))
        dd = {cal(19): {"10:00": cdec("97", m, "104", "100", vS("10:00"), -1)}}
        rs.append(R(c, crun(cal), cexp(ch, dd, un),
                    "s is day 18. For day 19 the previous day is 17: previous close 104, equity "
                    "E = %s from row 17, which day 17 wrote. Its band window is days 17 to 4 and "
                    "reaches day 4, a move of 0.024. Its daily return is 96/104 - 1 and covers "
                    "two sessions. %s %s." % (
                        s(e17, 4), "Unresolved on 18 and on 19 to %d; resolved after that." %
                        last_un if un else "Every minute of day 18 is verified: resolved on "
                        "every day, with the figures of case (a).", "; ".join(ch.words))))
    return case(name, "Calendar session s (day 18) has no row in the file: " + what, data, rs)


CASES62 = (
    ("a-g-data", "every minute is G-data.", [(18, "09:30-15:59", "G-data")], True),
    ("a-no-class", "no class is supplied.", [], True),
    ("b", "no trade printed in the whole session; every minute is G-notrade.",
     [(18, "09:30-15:59", "G-notrade")], False))


def b62():
    fixture("B-62", "Code files: a calendar session is absent from the file",
            [case62(*(x + (FOUR,))) for x in CASES62],
            [(PAPER + EXEC, "The row is about code files. A previous session without a bar is "
              "B-42 to B-44 for paper and -exec files.")], questions=[CLASS_Q, LAB_Q])


def b63():
    cases = [case_i("B-58", [B1PY, B2PY]), case_i("B-59-i", [B1ML, B2ML]),
             case_ii("B-59-ii", FOUR), case_iii("B-59-iii", FOUR),
             case60("B-60", [B1PY, B2PY]), case60("B-61", [B1ML, B2ML]),
             case62(*(("B-62-a",) + CASES62[0][1:] + (FOUR,))),
             case62(*(("B-62-b",) + CASES62[2][1:] + (FOUR,)))]
    for c in cases:
        c["note"] += " First output only: the reconciliation table."
    fixture("B-63", "B-58 to B-62 again: the reconciliation table beside every other output",
            cases, [(PAPER + EXEC, "The row is about code files.")],
            ["The second expected output of every case, that is everything a code file says "
             "outside its reconciliation table (literal_skipped_row, how a skipped, absent or "
             "later session counts, rules 3 and 4 of SPEC 0.3 after them), rests on F-B12 and "
             "H-17 and is not written."], [CLASS_Q, LAB_Q])


# ================================================================ B-57

def b57():
    cases = []
    g15 = [(15, "09:30-15:59", "G-notrade")]
    base = {4: "h105", 12: "h105", 15: None, 19: "L"}
    specs = [
        ("a", "the previous close is unknown: the last bar of t-1 (day 18) is missing with "
         "G-data", {18: {"use": "h", "omit": ["15:59"]}}, [(18, "15:59", "G-data")],
         "previous_close", "100", PC_NONE),
        ("b", "bar 09:30 of t is missing with G-data", {19: {"use": "L", "omit": ["09:30"]}},
         [(19, "09:30", "G-data")], "opening_input", None, PC_STD),
        ("c", "the band window is unresolved at 14:30: bar 14:29 of t-2 (day 17) is missing "
         "with G-data", {17: {"use": "h", "omit": ["14:29"]}}, [(17, "14:29", "G-data")],
         "band_window", "100", PC_STD)]
    for key, what, extra, gaps, ctx, oday, pc in specs:
        cal = Cal(20)
        rs = []
        for g in B2S:
            rs.append(R(g, run(g, cal, 19, 20), {
                "status": "completed",
                "sessions": {
                    cal(19): ses(g, "priced", A0, 0, [NTV], oday=oday, pc=pc,
                                 vol=("undefined_market_fact", None, None)),
                    cal(20): ses(g, "priced", A0, 0, [NTV], pc=PC104,
                                 vol=("undefined_market_fact", None, None))},
                "trades": [], "cell": cell("complete", 2, 2, 0)},
                "No trade printed in t-4 (day 15): sd is undefined by rule and that decides the "
                "session, whatever else is missing (SPEC 4.9, IC-14). A priced zero; the other "
                "gap raises no flag. The next session reads A = 100000, known."))
        for g in B01:
            ts, dd, w = [], None, "No order is modelled."
            if key == "c":
                ts = [L_open(g, cal(19), 1000)]
                dd = {cal(19): {
                    "10:00": dec(g, "103", S01, HI, LO, vL("10:00"), "substituted",
                                 cal.down((18, 16), (14, 4)), [[cal(15), "absent_notrade"]], 0,
                                 "open_long"),
                    "14:30": dec_unres(1)}}
                w = "The long of 10:00 is listed without an exit."
            e = {"status": "completed",
                 "sessions": {cal(19): ses(g, "unpriced", A0, None, [DQ], [ctx], oday=oday,
                                           pc=pc)},
                 "trades": ts, "cell": cell("incomplete", 1, 0, 1, own=[cal(19)])}
            if dd:
                e["decisions"] = dd
            rs.append(R(g, run(g, cal, 19, 19), e,
                        "The same session in a file that reads no sd: the unknown input leaves "
                        "it without a recorded return. " + w))
        cases.append(case(key, "t is day 19, a long day; no trade printed in t-4 (day 15). In "
                          "the same session %s." % what,
                          inp(cal, mix(base, extra), g15 + gaps), rs))
    fixture("B-57", "Volatility undefined by a verified absence, beside an unknown input",
            cases, [(CODE, "SPEC 4.9 is not applied to a code file. Its volatility branch and "
                     "the status of its inputs are B-40, B-41 and B-62.")])


# ================================================================ B-64

DPC = "decision_price_carried"


def b64():
    cal, cases, sdv = Cal(18), [], sd(STD18)
    vol, win = ("complete", sdv, cal.down((17, 3))), cal.down((17, 4))
    base = {3: "h105", 11: "h105"}
    TH = [P0, P1, P2]

    def add(name, note, day, gaps, halts, fn, groups=TH):
        rs = [R(g, run(g, cal, 18, 18), *fn(g, shares(g, A0, sdv))) for g in groups]
        cases.append(case(name, "t is day 18. " + note, inp(cal, mix(base, {18: day}), gaps,
                                                            halts), rs))

    def priced(g, ts, flags, dd):
        return {"status": "completed",
                "sessions": {cal(18): ses(g, "priced", A0, sum((t["net"] for t in ts),
                                                               Fraction(0)), flags, vol=vol)},
                "trades": ts, "decisions": {cal(18): dd}, "cell": ONE}

    def lost(g, ts, flags, ctx, dd):
        e = {"status": "completed",
             "sessions": {cal(18): ses(g, "unpriced", A0, None, flags, ctx, vol=vol)},
             "trades": ts, "cell": cell("incomplete", 1, 0, 1, own=[cal(18)])}
        if ctx is None:
            e["sessions"][cal(18)].pop("unpriced_context")
        if dd:
            e["decisions"] = {cal(18): dd}
        return e

    def D(g, p, v, pos, act, flags=()):
        return dec(g, p, S01, HI, LO, v, "complete", win, [], pos, act, flags)

    # ---- B-22: the decision bar is missing
    for cls, gaps, halts in (
            ("notrade", [(18, "11:29", "G-notrade")], ()),
            ("halt", [(18, "11:29", "G-halt")], [(18, "11:29:00", "11:30:00")])):
        def f(g, sh):
            t, v = L_trade(g, cal(18), sh), vw(("100", 29), ("103", 90))
            return priced(g, [t], [DPC], {"11:30": D(g, "103", v, 1, "none", [DPC])}), (
                "p[11:30] is the close of 11:28, 103, the last traded price; VWAP runs over the "
                "119 bars that exist, %s. p is above UB = 101.505%s: the long stands. %s. %s." % (
                    s(v), "" if g.b0 else " and VWAP", size_why(g, A0, sdv, sh), tw(t)))
        add("22-hold-" + cls, "B-22: bar 11:29, the decision bar of 11:30, is missing with "
            "G-%s; the price carried leaves the long open." % cls, {"use": "L", "omit": [
                "11:29"]}, gaps, halts, f)

    # Stop check on a carried price. 103 from 09:59, 100.20 from 11:20.
    drop = [["09:30", "09:58", "100.00", 1000], ["09:59", "11:19", "103.00", 1000],
            ["11:20", "15:59", "100.20", 1000]]
    for cls, omit, nx, nx_open, gaps, halts, n, flag in (
            ("notrade", "11:29", "11:30", "100.30", [(18, "11:29", "G-notrade")], (), 9,
             "exit_ref_delayed"),
            ("halt", "11:25-11:34", "11:35", "100.40", [(18, "11:25-11:34", "G-halt")],
             [(18, "11:25:00", "11:35:00")], 5, "exit_after_halt")):
        day = {"segments": drop, "omit": [omit],
               "bars": {nx: [nx_open, nx_open, "100.00", "100.20", 1000]}}

        def f(g, sh):
            v = vw(("100", 29), ("103", 81), ("100.20", n))
            if g.b0:
                t = trade(g, cal(18), 1, sh, "09:59", "103", "15:59", "100.20", "scheduled")
                return priced(g, [t], [DPC], {"11:30": D(g, "100.20", v, 1, "none", [DPC])}), (
                    "p carried = 100.20 lies between LB = 99 and UB: B0 has no stop and holds. "
                    + size_why(g, A0, sdv, sh) + ". " + tw(t) + ".")
            t = trade(g, cal(18), 1, sh, "09:59", "103", nx, nx_open, "signal", [flag], COND)
            return priced(g, [t], [DPC, flag], {
                "11:30": D(g, "100.20", v, 1, "close", [DPC]),
                "12:00": D(g, "100.20", v12[cls], 0, "none")}), (
                "p carried = 100.20 is below the stop, max(101.505, %s): the long is closed. Its "
                "fill reference, bar 11:29, is the missing one, so the closing-order table of "
                "SPEC 2.5 gives the open of bar %s, %s, a conditional scenario. %s. %s." % (
                    s(v), nx, nx_open, size_why(g, A0, sdv, sh), tw(t)))
        # VWAP at 12:00: the bar after the gap has a typical price of (open + 100 + 100.20)/3.
        tp = (F(nx_open) + F("100") + F("100.20")) / 3
        v12 = {"notrade": vw(("100", 29), ("103", 81), ("100.20", 9), (tp, 1), ("100.20", 29)),
               "halt": vw(("100", 29), ("103", 81), ("100.20", 5), (tp, 1), ("100.20", 24))}
        add("22-stop-" + cls, "B-22: %s missing with G-%s; the last traded price, 100.20, is "
            "below the stop." % ("bar 11:29 is" if cls == "notrade" else
                                 "bars 11:25 to 11:34 are", cls), day, gaps, halts, f)

    # An opening order at a missing decision bar. 103 from 11:20.
    rise = [["09:30", "11:19", "100.00", 1000], ["11:20", "15:59", "103.00", 1000]]
    v1130 = vw(("100", 110), ("103", 9))

    def f(g, sh):
        t = trade(g, cal(18), 1, sh, "11:59", "103", "15:59", "104", "scheduled")
        fl = [DPC, "entry_expired_no_print"]
        return priced(g, [t], fl, {
            "11:30": D(g, "103", v1130, 0, "open_long", fl),
            "12:00": D(g, "103", vw(("100", 110), ("103", 39)), 0, "open_long")}), (
            "p carried = 103 opens a long at 11:30. Its fill reference is the missing bar: no "
            "print in its lifetime, no fill (SPEC 2.5, G-notrade). The file is flat and takes the "
            "12:00 decision as usual (IC-25), which fills at p[12:00] = 103. %s. %s." % (
                size_why(g, A0, sdv, sh), tw(t)))
    add("22-open-notrade", "B-22: the price is 103 from 11:20; bar 11:29 is missing with "
        "G-notrade. The 11:30 decision opens a position.",
        {"segments": rise, "omit": ["11:29"],
         "bars": {"15:59": ["103.00", "104.00", "103.00", "104.00", 1000]}},
        [(18, "11:29", "G-notrade")], (), f)

    back = [["09:30", "11:19", "100.00", 1000], ["11:20", "11:58", "103.00", 1000],
            ["11:59", "15:59", "100.00", 1000]]
    for cls, gaps, halts, flag in (
            ("notrade-zero", [(18, "11:29", "G-notrade")], (), "entry_expired_no_print"),
            ("halt-zero", [(18, "11:29", "G-halt")], [(18, "11:29:00", "11:30:00")],
             "no_order_halt")):
        def f(g, sh):
            return priced(g, [], [DPC, flag], {
                "11:30": D(g, "103", v1130, 0, "open_long", [DPC, flag]),
                "12:00": D(g, "100", vw(("100", 110), ("103", 38), ("100", 1)), 0, "none")}), (
                "The 11:30 decision opens a long on p carried = 103. %s The price is back at 100 "
                "from 11:59: no later signal. No trade; a priced zero." % (
                    "The halt began before the decision and is known: the order is not sent "
                    "(IC-20)." if flag == "no_order_halt" else
                    "The order finds no print in the missing minute and expires."))
        add("22-open-" + cls, "B-22: as before with the price back at 100 from 11:59; bar 11:29 "
            "is missing with G-%s." % cls.split("-")[0], {"segments": back, "omit": ["11:29"]},
            gaps, halts, f)

    # A reversal at a missing decision bar. 103 from 09:59, 97 from 11:20.
    rev = [["09:30", "09:58", "100.00", 1000], ["09:59", "11:19", "103.00", 1000],
           ["11:20", "15:59", "97.00", 1000]]

    def f(g, sh):
        v = vw(("100", 29), ("103", 81), ("97", 9))
        t1 = trade(g, cal(18), 1, sh, "09:59", "103", "11:30", "97.10", "signal",
                   ["exit_ref_delayed"], COND)
        t2 = trade(g, cal(18), -1, sh, "11:59", "97", "15:59", "96", "scheduled")
        fl = [DPC, "entry_expired_no_print"]
        return priced(g, [t1, t2], fl + ["exit_ref_delayed"], {
            "11:30": D(g, "97", v, 1, "reverse_to_short", fl),
            "12:00": D(g, "97", vw(("100", 29), ("103", 81), ("97", 39)), 0, "open_short")}), (
            "p carried = 97 is below LB = 99%s: one closing and one opening order. The closing "
            "leg takes the open of the next bar, 11:30 at 97.10; the opening leg finds no print "
            "and expires. Flat at 12:00, p = 97: short. %s. %s / %s." % (
                "" if g.b0 else " and below the stop", size_why(g, A0, sdv, sh), tw(t1), tw(t2)))
    add("22-reverse-notrade", "B-22: the price falls to 97 at 11:20 with a long open; bar 11:29 "
        "is missing with G-notrade.",
        {"segments": rev, "omit": ["11:29"],
         "bars": {"11:30": ["97.10", "97.10", "96.90", "97.00", 1000],
                  "15:59": ["97.00", "97.00", "96.00", "96.00", 1000]}},
        [(18, "11:29", "G-notrade")], (), f)

    for cls, gaps in (("g-data", [(18, "11:29", "G-data")]), ("no-class", [])):
        def f(g, sh):
            return lost(g, [L_open(g, cal(18), sh)], [DQ], ["decision_bar"] if g.b0 else None,
                        {"11:30": dec_unres(1, None)}), (
                "p[11:30] is unknown, so the position's state from 11:30 is unknown: no recorded "
                "return. " + size_why(g, A0, sdv, sh))
        add("22-" + cls, "B-22: bar 11:29 is missing with %s; a long is open." % (
            "G-data" if gaps else "no class"), {"use": "L", "omit": ["11:29"]}, gaps, (), f)

    # ---- B-23: a bar that is not a decision bar is missing before the last decision
    for cls, gaps, halts in (
            ("notrade", [(18, "11:15", "G-notrade")], ()),
            ("halt", [(18, "11:15", "G-halt")], [(18, "11:15:00", "11:16:00")])):
        def f(g, sh):
            t, v = L_trade(g, cal(18), sh), vw(("100", 29), ("103", 90))
            return priced(g, [t], [], {"11:30": D(g, "103", v, 1, "none")}), (
                "%s No other effect. %s. %s." % (
                    "B0 reads no VWAP." if g.b0 else "VWAP at 11:30 is exact without the empty "
                    "minute: %s." % s(v), size_why(g, A0, sdv, sh), tw(t)))
        add("23-" + cls, "B-23: bar 11:15 is missing with G-%s." % cls,
            {"use": "L", "omit": ["11:15"]}, gaps, halts, f)

    def f(g, sh):
        if g.b0:
            t = L_trade(g, cal(18), sh)
            return priced(g, [t], [], {"11:30": D(g, "103", None, 1, "none")}), (
                "The bar is an input to VWAP only and this file reads none: no effect, no flag; "
                "the gap is logged. " + tw(t) + ".")
        return lost(g, [L_open(g, cal(18), sh)], [DQ], ["vwap_input"],
                    {"11:00": D(g, "103", vL("11:00"), 1, "none"),
                     "11:30": dec_unres(1, None)}), (
            "VWAP is unknown from 11:15, so the 11:30 decision cannot be evaluated: no recorded "
            "return. The 11:00 decision stands. " + size_why(g, A0, sdv, sh))
    add("23-g-data", "B-23: bar 11:15 is missing with G-data.", {"use": "L", "omit": ["11:15"]},
        [(18, "11:15", "G-data")], (), f)

    # ---- B-24: the last regular bar, and a gap after the last decision
    def f(g, sh):
        return lost(g, [L_open(g, cal(18), sh)], ["execution_unobservable"], ["scheduled_exit"],
                    None), ("The halt is in force at the close: the position cannot be closed in "
                            "the session and no return is recorded. " + size_why(g, A0, sdv, sh))
    add("24-last-halt", "B-24: bar 15:59 is missing with G-halt; the halt is in force at the "
        "close.", {"use": "L", "omit": ["15:59"]}, [(18, "15:59", "G-halt")],
        [(18, "15:59:00", None)], f)

    def f(g, sh):
        t = trade(g, cal(18), 1, sh, "09:59", "103", "15:58", "103.50", "scheduled",
                  ["scheduled_exit_carried"], COND)
        return priced(g, [t], ["scheduled_exit_carried"],
                      {"15:30": D(g, "103", vL("15:30"), 1, "none")}), (
            "The exit is at the close of the latest existing bar, 15:58, 103.50: a conditional "
            "scenario, not idealised. %s. %s." % (size_why(g, A0, sdv, sh), tw(t)))
    add("24-last-notrade", "B-24: bar 15:59 is missing with G-notrade; bar 15:58 closes at "
        "103.50.", {"use": "L", "omit": ["15:59"], "bars": {
            "15:58": ["103.00", "103.50", "103.00", "103.50", 1000]}},
        [(18, "15:59", "G-notrade")], (), f)

    for cls, gaps in (("g-data", [(18, "15:59", "G-data")]), ("no-class", [])):
        def f(g, sh):
            return lost(g, [L_open(g, cal(18), sh)], [DQ], ["scheduled_exit"], None), (
                "No exit price is assumed: no recorded return. " + size_why(g, A0, sdv, sh))
        add("24-last-" + cls, "B-24: bar 15:59 is missing with %s." % (
            "G-data" if gaps else "no class"), {"use": "L", "omit": ["15:59"]}, gaps, (), f)

    def f(g, sh):
        t = L_trade(g, cal(18), sh)
        return priced(g, [t], [], {"15:30": D(g, "103", vL("15:30"), 1, "none")}), (
            "Nothing is tested between the last decision's fill and the last regular bar: no "
            "effect, no flag. %s. %s." % (size_why(g, A0, sdv, sh), tw(t)))
    add("24-after-last-decision", "B-24: bar 15:45 is missing with G-data; the last regular bar "
        "exists.", {"use": "L", "omit": ["15:45"]}, [(18, "15:45", "G-data")], (), f)

    fixture("B-64", "B-22 to B-24 again, on the paper files", cases,
            [(EXEC, "B-22 to B-24 are the -exec fixtures."),
             (CODE, "paper_gap_rule is a setting of the paper files. A code file reads the rows "
              "present (SPEC 4.4, 4.10).")],
            questions=["Decision bar missing with G-data (or no class) in a file that reads "
                       "VWAP. SPEC 2.6 lists the decision bar and 'any other bar ... which is an "
                       "input to VWAP' apart, which gives unpriced_context = [decision_bar]. But "
                       "VWAP[t, m] (SPEC 4.1) sums up to and including the decision bar, and "
                       "INTERFACE 3.1 lists 'every unknown input tested at that point', which "
                       "gives [decision_bar, vwap_input]. Left out for B1-paper and B2-paper in "
                       "cases 22-g-data and 22-no-class; stated for B0-paper, which reads no "
                       "VWAP.",
                       "At a decision whose decision bar or VWAP is unknown, INTERFACE 3.3 does "
                       "not say whether band_window_status, window_dates and passed_over are "
                       "still given (IC-15 tests the bar and VWAP before the band). Left out of "
                       "those records.",
                       "INTERFACE 3.2 lists carried_through_halt and carried_through_notrade "
                       "among the trade flags without naming a strategy. SPEC 2.6 gives them in "
                       "the Strategy A table only; its Strategy B table has decision_price_carried "
                       "and no flag for another bar. IC-27 says they 'belong to earlier minutes', "
                       "again without naming a strategy. The fixture follows the Strategy B table: a "
                       "B position open across a verified gap carries neither flag."])


def main():
    for f in (b32, b33, b34, b35, b36, b37, b38, b39, b40, b41, b42, b43, b44, b45, b46, b47,
              b48, b49, b50, b51, b52, b53, b54, b55, b56, b57, b58, b59, b60, b61, b62, b63,
              b64):
        f()
    os.makedirs(OUT, exist_ok=True)
    for name in sorted(FIX, key=lambda x: int(x[2:])):
        with open(os.path.join(OUT, name + ".json"), "w", encoding="utf-8") as fh:
            fh.write(dump(FIX[name]) + "\n")
    print("%d files written to %s" % (len(FIX), OUT))


if __name__ == "__main__":
    main()
