#!/usr/bin/env python3
"""Fixtures B-1 to B-31: hand-built bars and hand-worked expected outputs.

Prototype, provisional configuration. Synthetic data only.

    python3 fixtures/build_B1.py        writes fixtures/B/B-1.json ... B-31.json

There is no strategy in this file. Every outcome (which decision acts, which bar a
price is taken from, which sessions are in a window, which flag is set) is written
below as a literal, read from the specification text. The helpers do plain arithmetic
on those literals: a band from a stated average move and reference price, a VWAP from
stated groups of bars, a net result from stated prices, a share count that is stated
and then checked against its own quotient.

`audit()` compares the literals with the bars they name (the stated price is the
close or the open of the stated bar; the stated VWAP is the sum over the stated
bars; the stated average move is the mean over the stated dates). It finds typing
errors. It decides nothing.
"""
import json
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "tools"))
import fixture_format as ff            # noqa: E402

getcontext().prec = 60
LABEL = "prototype, provisional configuration; synthetic"

# ---------------------------------------------------------------- dates and history

CAL = ff.calendar("2099-01-05", 21)
D = {i + 1: c[0] for i, c in enumerate(CAL)}       # D[1] = 2099-01-05, a Monday
T = D[17]                                          # the session under test
assert T == "2099-01-27" and D[21] == "2099-02-02"

DEC_BARS = ["09:59", "10:29", "10:59", "11:29", "11:59", "12:29",
            "12:59", "13:29", "13:59", "14:29", "14:59", "15:29"]


def _tpl(o, h, l, c):
    return {"segments": [["09:30", "15:58", "128.00", 1000]],
            "bars": {m: [o, h, l, c, 1000] for m in DEC_BARS}}


# A history day opens at 128.00 and is flat there. Only the twelve decision bars move:
# up closes at 130.00 and down at 126.00 (a move of exactly 2/128 = 1/64), loud at
# 132.00 (4/128 = 1/32). 1/64 and 1/32 are exact in binary as well.
TPL = {"up": _tpl("128.00", "130.00", "128.00", "130.00"),
       "down": _tpl("128.00", "128.00", "126.00", "126.00"),
       "loud": _tpl("128.00", "132.00", "128.00", "132.00")}
S64 = F(1, 64)
S15 = (13 * F(1, 64) + F(1, 32)) / 14              # 13 ordinary days and one loud: 15/896

STD = ["128.00", "131.00", "129.80", "131.20", "130.10", "131.60", "130.40", "131.90",
       "130.20", "131.50", "130.30", "131.80", "130.60", "131.40", "130.50", "132.00"]
CALM = ["131.00", "131.60", "130.90", "131.70", "131.00", "131.50", "130.80", "131.60",
        "131.10", "131.80", "131.00", "131.70", "131.20", "131.90", "131.30", "132.00"]
KINDS = ["loud", "loud", "up", "down", "up", "down", "up", "down",
         "up", "down", "up", "down", "up", "down", "up", "down"]


def with_close(closes, **kw):
    """The same list with some closes replaced: with_close(STD, d16='130.00')."""
    out = list(closes)
    for k, v in kw.items():
        out[int(k[1:]) - 1] = v
    return out


def hist(closes, kinds=KINDS):
    """History days 1..n: the template named, and the last bar flat at the close."""
    return {D[i + 1]: {"use": kinds[i], "bars": {"15:59": [c, c, c, c, 1000]}}
            for i, c in enumerate(closes)}


def day(*segs, **kw):
    """A day under test. segs: (from, to, price, volume), flat bars."""
    out = {"segments": [list(s) for s in segs]}
    out.update(kw)
    return out


def bar(px, vol=1):
    return [px, px, px, px, vol]


# ---------------------------------------------------------------- arithmetic helpers

def num(x):
    """Fraction or Decimal to a JSON number, whole numbers as integers."""
    if isinstance(x, (F, Decimal)):
        return int(x) if x == int(x) and abs(x) < 10 ** 9 else float(x)
    return x


def vw(*groups):
    """VWAP of stated groups (typical price, volume of each bar, number of bars)."""
    pv = sum(F(p) * v * n for p, v, n in groups)
    return pv / sum(v * n for p, v, n in groups)


def tp3(h, l, c):
    return (F(h) + F(l) + F(c)) / 3


def stdev(closes, divisor):
    """Sample standard deviation of the returns between the stated closes, in order."""
    r = [F(b) / F(a) - 1 for a, b in zip(closes, closes[1:])]
    assert divisor == len(r) - 1
    m = sum(r) / len(r)
    v = sum((x - m) ** 2 for x in r) / divisor
    return (Decimal(v.numerator) / Decimal(v.denominator)).sqrt()


def dec_(x):
    x = F(x)
    return Decimal(x.numerator) / Decimal(x.denominator)


def is_floor(n, equity, lev, price):
    q = dec_(equity) * dec_(lev) / dec_(price)
    assert n <= q < n + 1, (n, q)
    return n


def is_round(n, equity, lev, price):
    q = dec_(equity) * dec_(lev) / dec_(price)
    assert abs(q - n) < Decimal("0.47"), (n, q)     # never near a half
    return n


# Which closes each file reads for a session that is day 17 of the file (SPEC 4.9 and
# the table of the first 17 days in SPEC 4.10), as day numbers.
VOL_PAPER = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
VOL_PY = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
VOL_MAT = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]


def pick(closes, days):
    return [closes[k - 1] for k in days]


def counts(oday, closes, P, P2, X2, C, CP2, CM2, code16=None):
    """The stated share counts of a session on day 17, equity 100,000, each checked.

    P floor(A/O); P2 floor(A*min(4,.02/sd)/O); X2 floor(A*min(1,.02/sd)/O);
    C round(A/O); CP2, CM2 round(A*min(4,.02/sd)/O) with the listing's own window.
    code16 is the close of day 16 as the listings read it, when it differs."""
    sd = stdev(pick(closes, VOL_PAPER), 13)
    cc = with_close(closes, d16=code16) if code16 is not None else closes
    sp, sm = stdev(pick(cc, VOL_PY), 13), stdev(pick(cc, VOL_MAT), 14)
    v = Decimal("0.02")
    is_floor(P, 100000, 1, oday)
    is_floor(P2, 100000, F(min(Decimal(4), v / sd)), oday)
    is_floor(X2, 100000, F(min(Decimal(1), v / sd)), oday)
    is_round(C, 100000, 1, oday)
    is_round(CP2, 100000, F(min(Decimal(4), v / sp)), oday)
    is_round(CM2, 100000, F(min(Decimal(4), v / sm)), oday)
    lev = min(Decimal(4), v / sd)
    return {"P": P, "P2": P2, "X2": X2, "C": C, "CP2": CP2, "CM2": CM2,
            "sd": sd, "sp": sp, "sm": sm, "O": oday,
            "tP": "%d = floor(100000/%s = %.2f)" % (P, oday, F(100000) / F(oday)),
            "tP2": "sd of 14 returns = %.8f, 0.02/sd = %.5f, %d = floor(100000 x %.5f / %s)"
                   % (sd, v / sd, P2, lev, oday),
            "tX2": "sd = %.8f, min(1, 0.02/sd = %.5f), %d = floor of the quotient"
                   % (sd, v / sd, X2),
            "tC": "%d = round(100000/%s = %.2f)" % (C, oday, F(100000) / F(oday)),
            "tCP2": "sd of 14 returns ending at t-2 = %.8f, %d = round(100000 x %.5f / %s)"
                    % (sp, CP2, min(Decimal(4), v / sp), oday),
            "tCM2": "sd of 15 returns ending at t-1 = %.8f, %d = round(100000 x %.5f / %s)"
                    % (sm, CM2, min(Decimal(4), v / sm), oday)}


# ---------------------------------------------------------------- trades

SIDE = {1: "long", -1: "short"}
SX = ["scheduled_exit_approx"]
IDP = "idealised:same_print_as_decision"
IDZ = "idealised:zero_latency_next_print"
NBO = "next_bar_open_proxy"
CBS = "conditional_bar_scenario"
SCH = "scheduled_close"


def _trade(date, side, sh, eb, er, xb, xr, xt, s, comm, ec, xc, flags, priced):
    ep, xp = F(er) + side * F(s), F(xr) - side * F(s)
    rps = side * (xp - ep) - 2 * F(comm)
    t = {"date": date, "side": side, "shares": sh, "entry_bar": eb, "entry_ref": F(er),
         "entry_price": ep, "entry_class": ec, "exit_bar": xb, "exit_ref": F(xr),
         "exit_price": xp, "exit_class": xc, "exit_type": xt, "result_per_share": rps,
         "net": sh * rps if priced and sh is not None else None, "flags": list(flags)}
    t["_why"] = "%s: in %s, out %s, %s a share%s" % (
        SIDE[side], float(ep), float(xp), float(rps),
        "" if t["net"] is None else ", x %d = %s" % (sh, float(t["net"])))
    return t


def tp(row, sh, date=T, flags=(), ec=IDP, xc=IDP, priced=True):
    """Paper file. row = (side, entry bar, price, exit bar, price, exit type)."""
    side, eb, er, xb, xr, xt = row
    return _trade(date, side, sh, eb, er, xb, xr, xt, "0.001", "0.0035", ec, xc,
                  flags, priced)


COST = {"S1": ("0.01", "0.0035"), "S2": ("0.02", "0.0035"), "Gross": ("0", "0"),
        "Paper cost": ("0.001", "0.0035")}


def te(row, sh, date=T, flags=None, lvl="E1", cost="S1", xc=None, priced=True):
    """-exec file. A scheduled exit has its own class and flag (IC-29, IC-36)."""
    side, eb, er, xb, xr, xt = row
    ec = {"E0": IDZ, "E1": NBO}[lvl]
    if xc is None:
        xc = {"signal": ec, "scheduled": SCH}[xt]
    if flags is None:
        flags = {"signal": [], "scheduled": SX}[xt]
    s, c = COST[cost]
    return _trade(date, side, sh, eb, er, xb, xr, xt, s, c, ec, xc, flags, priced)


def held(side, sh, eb, er, date=T):
    """-exec trade still open when modelling stops: null in every exit field."""
    ep = F(er) + side * F("0.01")
    return {"date": date, "side": side, "shares": sh, "entry_bar": eb, "entry_ref": F(er),
            "entry_price": ep, "entry_class": NBO, "exit_bar": None, "exit_ref": None,
            "exit_price": None, "exit_class": None, "exit_type": None,
            "result_per_share": None, "net": None, "flags": [],
            "_why": "%s: in %s, no exit is modelled" % (SIDE[side], float(ep))}


def tc(row, sh, date=T):
    """Code file, doubles: no slippage; result before commission; $0.35 minimum."""
    side, eb, er, xb, xr, xt = row
    rps = side * (float(xr) - float(er))
    comm = max(0.35, 0.0035 * sh)
    net = rps * sh - 2 * comm
    return {"date": date, "side": side, "shares": sh, "entry_bar": eb,
            "entry_ref": float(er), "entry_price": float(er), "exit_bar": xb,
            "exit_ref": float(xr), "exit_price": float(xr), "exit_type": xt,
            "result_per_share": rps, "net": net, "flags": [], "_gross": rps * sh,
            "_why": "%s: in %s, out %s, x %d, less 2 x %.4f = %.6f"
                    % (SIDE[side], er, xr, sh, comm, net)}


# ---------------------------------------------------------------- sessions

def ses(trades=(), flags=(), A=100000, status="priced", ctx=(), eq="known", **kw):
    """Paper or -exec session. Net is the sum of the stated trades."""
    net = sum((t["net"] for t in trades), F(0)) if status == "priced" else None
    out = {"status": status, "equity_status": eq, "A": A, "net": net,
           "ret": None if net is None else (net / F(A) if A is not None else 0),
           "flags": sorted(flags), "unpriced_context": sorted(ctx)}
    out.update(kw)
    return out


WARM = {"status": "warmup", "equity_status": "known", "A": 100000, "net": None,
        "ret": None, "flags": [], "unpriced_context": []}


def cses(trades, sh, oday, pc, A=100000.0, dvol=None, src="written", status="resolved",
         labels=(), b2=False):
    """Code file, a processed day: the listing's own row."""
    orders = 2 * len(trades)
    gross = sum(t["_gross"] for t in trades)
    comm = orders * max(0.35, 0.0035 * sh)
    net = gross - comm
    out = {"literal_row": "processed", "literal_input_status": status,
           "literal_aum_source": src, "aum_read": A, "shares": sh, "orders": orders,
           "gross": gross, "commission": comm, "net": net, "ret": net / A,
           "aum": A + net, "prev_close_adjusted": float(pc), "Oday": float(oday),
           "labels": sorted(labels),
           "flags": ["literal_input_unresolved"] if status == "unresolved" else []}
    if b2:
        out["spy_dvol"] = None if dvol is None else float(dvol)
    return out


# ---------------------------------------------------------------- decisions

def dc(p, sg, hi, lo, v, wd=None, st="complete", **kw):
    """One decision. hi and lo are the stated reference prices of the two bands."""
    hi, lo = F(hi), F(lo)
    out = {"p": F(p), "sigma": sg, "UB": hi * (1 + sg), "LB": lo * (1 - sg), "vwap": v,
           "band_window_status": st, "_wd": wd or WIN}
    out.update(kw)
    return out


def noband(p, v, **kw):
    """A decision under W-strict with no band."""
    out = {"p": F(p), "sigma": None, "UB": None, "LB": None, "vwap": v,
           "band_window_status": "undefined_market_fact", "window_dates": None,
           "passed_over": None}
    out.update(kw)
    return out


# The 14 sessions before day 17, newest first.
WIN = [D[k] for k in (16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3)]
UNRES = {"p": None, "sigma": None, "UB": None, "LB": None, "vwap": None,
         "action": "unresolved"}


def acted(decs, acts, vwap=True):
    """The stated decisions with the position, action and flags of one file."""
    out = {}
    for tau, a in acts.items():
        d = dict(decs[tau])
        d["position_before"], d["action"] = a[0], a[1]
        d["flags"] = sorted(a[2]) if len(a) > 2 else []
        if not vwap:
            d["vwap"] = None
        out[tau] = d
    return out


def signals(decs, sig):
    """The same for a code file: its record has no other field."""
    return {tau: dict({k: decs[tau][k] for k in ("p", "sigma", "UB", "LB", "vwap")},
                      signal=s, _wd=decs[tau].get("_wd")) for tau, s in sig.items()}


# ---------------------------------------------------------------- orders

def hms(tau, sec=0):
    n = ff.t2m(tau) * 60 + sec
    return "%02d:%02d:%02d" % (n // 3600, n // 60 % 60, n % 60)


def order(kind, side, sh, tau, fill=None, outcome="filled", gap=None, fc=None,
          life="F-AX3", expiry=None, date=T, lvl="E1", dl=(1, 0, 1, 1)):
    """One order row. fill = (bar, price). expiry is stated when it is not the end of
    the fill-reference minute."""
    if lvl == "E0":
        dl = (0, 0, 0, 0)
    ref = {"E0": 0, "E1": 60}[lvl]
    a, b, c = dl[0], dl[0] + dl[1], dl[0] + dl[1] + dl[2]
    o = {"date": date, "kind": kind, "side": side, "shares": sh,
         "decision_bar_end_ts": hms(tau), "data_available_ts": hms(tau, a),
         "decision_ts": hms(tau, b), "order_submit_ts": hms(tau, c),
         "order_live_ts": hms(tau, c + dl[3]), "fill_ref_bar_start_ts": hms(tau, ref),
         "lifetime_rule": life if kind == "open" else None,
         "entry_expiry_ts": (expiry or hms(tau, ref + 60)) if kind == "open" else None,
         "outcome": outcome, "gap_class": gap, "fill_ts": None, "ref_price": None,
         "fill_class": None}
    if fill:
        o.update(fill_ts=hms(fill[0]), ref_price=F(fill[1]),
                 fill_class=fc or {"E0": IDZ, "E1": NBO}[lvl])
    return o


# ---------------------------------------------------------------- fixture files

A_FILES = ["A1-paper.touch", "A1-paper.through", "A2-paper.touch", "A2-paper.through",
           "A-nb2025", "A-nb2026", "A1-exec", "A2-exec"]
PAPER = ["B0-paper", "B1-paper", "B2-paper"]
EXEC = ["B1-exec.text", "B1-exec.code", "B2-exec.text", "B2-exec.code"]
X1, X2 = EXEC[:2], EXEC[2:]
C1 = ["B1-code-py", "B1-code-matlab"]
CODE = C1 + ["B2-code-py", "B2-code-matlab"]
DEL = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
R_CODE = {}


def r_paper(first=T, **ov):
    return dict({"first": first}, **({"overrides": ov} if ov else {}))


def r_exec(first=T, lvl="E1", cost="S1", margin="M-1x", dl=DEL, **ov):
    m = margin if isinstance(margin, dict) else {"scenario": margin}
    return dict({"first": first, "entry_level": lvl, "delays": dict(dl),
                 "cost": {"scenario": cost}, "margin": m},
                **({"overrides": ov} if ov else {}))


def clean(x):
    if isinstance(x, dict):
        return {k: clean(v) for k, v in x.items() if not k.startswith("_")}
    if isinstance(x, (list, tuple)):
        return [clean(v) for v in x]
    return num(x)


class Fx:
    def __init__(self, fid, title):
        self.o = {"fixture": fid, "title": title, "label": LABEL, "cases": [],
                  "not_applicable": [{"specs": A_FILES,
                                      "reason": "Strategy A file; the row is about Strategy B."}],
                  "withheld": [], "spec_questions": []}
        self.raw = []

    def case(self, name, note, days, cal=17, early=None, closes=STD, kinds=KINDS,
             gaps=None, halts=None, divs=None, second=None):
        c = [list(x) for x in CAL[:cal]]
        for k, v in (early or {}).items():
            c[k - 1][1] = v
        d = hist(closes, kinds)
        d.update(days)
        used = {x["use"] for x in d.values() if x and "use" in x}
        inp = {"calendar": c, "templates": {k: TPL[k] for k in TPL if k in used}, "days": d}
        for k, v in (("gaps", gaps), ("halts", halts), ("dividends", divs),
                     ("second", second)):
            if v:
                inp[k] = v
        self.o["cases"].append({"case": name, "note": note, "input": inp, "runs": []})
        self.raw.append((name, inp, []))
        return self

    def run(self, specs, run, why, trades=None, sessions=None, decisions=None,
            orders=None, cell=None, refusal=None):
        if refusal:
            e = {"status": "refused", "refusal": refusal}
        else:
            e = {"status": "completed"}
            if sessions is not None:
                e["sessions"] = sessions
            e["trades"] = trades
            for k, v in (("decisions", decisions), ("orders", orders), ("cell", cell)):
                if v is not None:
                    e[k] = v
            if trades is None:
                del e["trades"]
        if trades:
            why = why.rstrip() + " " + "; ".join(t["_why"] for t in trades) + "."
        self.o["cases"][-1]["runs"].append(
            {"specs": specs, "run": run, "expect": clean(e), "why": why})
        self.raw[-1][2].append((specs, run, e))
        return self

    def na(self, specs, reason):
        self.o["not_applicable"].append({"specs": specs, "reason": reason})
        return self

    def withheld(self, text):
        self.o["withheld"].append(text)
        return self

    def q(self, text):
        self.o["spec_questions"].append(text)
        return self

    def write(self):
        audit(self)
        fid = self.o["fixture"]
        p = os.path.join(HERE, "B", fid + ".json")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8") as f:
            json.dump(self.o, f, indent=1, ensure_ascii=False)
            f.write("\n")


# ---------------------------------------------------------------- typing check

def audit(fx):
    """Each literal against the bar, or the bars, it names. Decides nothing."""
    for name, inp, runs in fx.raw:
        x = ff.expand(inp)
        bars = {(r[0], r[1]): r[2:] for r in x["primary"]}
        s = x["second"]
        if s and not s["adjusted"] and s["convention_proof"]:
            for r in s["rows"]:
                bars.setdefault((r[0], r[1]), r[2:])
        for specs, run, e in runs:
            is_exec = specs[0] in EXEC
            is_code = specs[0] in CODE
            where = "%s %s %s" % (fx.o["fixture"], name, specs)
            for t in e.get("trades") or []:
                for b, ref, sched in ((t["entry_bar"], t["entry_ref"], False),
                                      (t["exit_bar"], t["exit_ref"],
                                       t["exit_type"] == "scheduled")):
                    if b is None:
                        continue
                    row = bars[(t["date"], b)]
                    px = row[0] if is_exec and not sched else row[3]
                    assert F(px) == F(str(ref)) if is_code else F(px) == ref, (where, b, px, ref)
            for d, taus in (e.get("decisions") or {}).items():
                for tau, q in taus.items():
                    if q.get("p") is None:
                        continue
                    last = ff.m2t(ff.t2m(tau) - 1)
                    if "decision_price_carried" in (q.get("flags") or []):
                        have = [b for dd, b in bars if dd == d and b <= last]
                        assert F(bars[(d, max(have))][3]) == q["p"], (where, tau)
                    else:
                        assert F(bars[(d, last)][3]) == q["p"], (where, tau, q["p"])
                    if q.get("vwap") is not None:
                        rows = [r for (dd, b), r in bars.items()
                                if dd == d and "09:30" <= b <= last]
                        pv = sum((F(r[1]) + F(r[2]) + F(r[3])) / 3 * r[4] for r in rows)
                        assert pv / sum(r[4] for r in rows) == q["vwap"], (where, tau, "vwap")
                    if q.get("sigma") is not None and q.get("_wd"):
                        mv = [abs(F(bars[(w, last)][3]) / F(bars[(w, "09:30")][0]) - 1)
                              for w in q["_wd"]]
                        assert sum(mv) / len(mv) == q["sigma"], (where, tau, "sigma")
                        if q.get("window_dates"):
                            assert q["window_dates"] == q["_wd"], where


# ---------------------------------------------------------------- the common pattern

def sx(rows):
    return SX if any(r[5] == "scheduled" for r in rows) else []


def eleven(fx, why, N, b0, b1, tx, kx, cf, pc, decs=None, acts=None, sig=None,
           decs_k=None, decs_c=None, flags=(), pcs="last_bar", pc_k=None, pc_c=None,
           cstat="resolved", clab=(), only=None, override=None):
    """Write the runs of the eleven Strategy B files for one session, day 17.

    b0, b1, tx, kx, cf: the stated trades (without share counts) of B0-paper, of
    B1-paper and B2-paper, of .text, of .code, and of the code files. acts: the stated
    position and action at each decision for 'b0', 'b1', 'tx', 'kx'. sig: the stated
    signal of the code files. Nothing is worked out here except cost and size."""
    decs, acts = decs or {}, acts or {}
    decs_k, decs_c = decs_k or decs, decs_c or decs
    pc_k, pc_c = pc_k or pc, pc_c or pc
    ov = override or {}
    base = {"Oday": F(N["O"]), "pc_status": pcs, "PC_raw": F(pc), "PC": F(pc)}
    b2 = {"vol_window_status": "complete", "sigma_d": N["sd"]}

    def dd(d, a, v=True):
        return {T: acted(d, acts[a], v)} if a in acts else None
    only = only or PAPER + EXEC + CODE

    def go(specs, run, w, tr, s, d):
        specs = [x for x in specs if x in only]
        if specs:
            fx.run(specs, run, "%s %s" % (why, w), tr, {T: s}, d)
    tr = [tp(r, N["P"]) for r in b0]
    go(["B0-paper"], r_paper(**ov), N["tP"] + ".", tr, ses(tr, flags, **base),
       dd(decs, "b0", False))
    tr = [tp(r, N["P"]) for r in b1]
    go(["B1-paper"], r_paper(**ov), N["tP"] + ".", tr, ses(tr, flags, **base), dd(decs, "b1"))
    tr = [tp(r, N["P2"]) for r in b1]
    go(["B2-paper"], r_paper(**ov), N["tP2"] + ".", tr, ses(tr, flags, **dict(base, **b2)),
       dd(decs, "b1"))
    for i, (rows, a, d, p) in enumerate(((tx, "tx", decs, pc), (kx, "kx", decs_k, pc_k))):
        bb = dict(base, PC=F(p))
        same = (i == 0 and tx == kx and acts.get("tx") == acts.get("kx")
                and decs is decs_k and pc == pc_k)
        if i == 1 and tx == kx and acts.get("tx") == acts.get("kx") \
                and decs is decs_k and pc == pc_k:
            continue
        s1 = X1 if same else [X1[i]]
        s2 = X2 if same else [X2[i]]
        fl = sorted(set(list(flags) + sx(rows)))
        tr = [te(r, N["P"]) for r in rows]
        go(s1, r_exec(**ov), "E1, S1. " + N["tP"] + ".", tr, ses(tr, fl, **bb), dd(d, a))
        tr = [te(r, N["X2"]) for r in rows]
        go(s2, r_exec(**ov), "E1, S1, M-1x. " + N["tX2"] + ".", tr,
           ses(tr, fl, **dict(bb, **b2)), dd(d, a))
    sg = {T: signals(decs_c, sig)} if sig else None
    if ov:
        return
    for specs, k, dv in ((C1, "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm")):
        tr = [tc(r, N[k]) for r in cf]
        go(specs, R_CODE, "Doubles, fills at the decision row's close. " + N["t" + k] + ".", tr,
           cses(tr, N[k], N["O"], pc_c, dvol=N[dv] if dv else None, b2=bool(dv),
                status=cstat, labels=clab), sg)


N_STD = counts("132.00", STD, P=757, P2=1462, X2=757, C=758, CP2=1292, CM2=1307)
HOLD_TXT = "Every later decision price stays above the band and VWAP."
CODE_NOTE = ("The code files also run on days 15 and 16 of the file. Their bands there are "
             "wider than any history bar moves, so they open nothing before day 17.")
FX = []


def fixture(fid, title):
    f = Fx(fid, title)
    FX.append(f)
    return f


# ================================================================ B-1

f = fixture("B-1", "14 identical prior sessions")
c = ["131.00", "130.00"] + ["132.00"] * 14
N = counts("132.00", c, P=757, P2=3030, X2=757, C=758, CP2=3030, CM2=3030)
k = ["loud", "loud"] + ["up"] * 14
v = {"10:00": vw(("132.00", 1000, 29), (tp3("134.10", "131.90", "134.06"), 1, 1)),
     "10:30": vw(("132.00", 1000, 29), (tp3("134.10", "131.90", "134.06"), 1, 1),
                 ("133.00", 1, 29), (tp3("134.20", "132.90", "134.07"), 1, 1))}
ds = {"10:00": dc("134.06", S64, "132.00", "132.00", v["10:00"], window_dates=WIN, passed_over=[]),
      "10:30": dc("134.07", S64, "132.00", "132.00", v["10:30"], window_dates=WIN, passed_over=[]),
      "15:30": dc("135.00", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 29), (tp3("134.10", "131.90", "134.06"), 1, 1),
                     ("133.00", 1, 29), (tp3("134.20", "132.90", "134.07"), 1, 1),
                     (tp3("134.30", "134.00", "134.25"), 1, 1),
                     (tp3("134.60", "134.10", "134.50"), 1, 1), ("135.00", 1, 298)))}
f.case("upper band", "Days 3 to 16 are identical: open 128.00, decision bars close at 130.00, "
       "last close 132.00. Days 1 and 2 move twice as far, so a window that reaches them has "
       "another average. The 10:00 price is one cent step below the band, the 10:30 price just "
       "above. " + CODE_NOTE,
       {T: day(("09:30", "09:58", "132.00", 1000), ("10:00", "10:28", "133.00", 1),
               ("10:32", "15:58", "135.00", 1), bars={
                   "09:59": ["132.00", "134.10", "131.90", "134.06", 1],
                   "10:29": ["133.00", "134.20", "132.90", "134.07", 1],
                   "10:30": ["134.10", "134.30", "134.00", "134.25", 1],
                   "10:31": ["134.20", "134.60", "134.10", "134.50", 1],
                   "15:59": ["135.00", "136.20", "134.90", "136.00", 1]})}, closes=c, kinds=k)
pr = [(1, "10:29", "134.07", "15:59", "136.00", "scheduled")]
ex = [(1, "10:31", "134.20", "15:59", "136.00", "scheduled")]
a = {"10:00": (0, "none"), "10:30": (0, "open_long"), "15:30": (1, "none")}
eleven(f, "Average move 2/128 = 1/64 on each of the 14 days, so UB = 132 x 65/64 = 134.0625 and "
       "LB = 132 x 63/64 = 129.9375. 134.06 is inside, 134.07 is above and above VWAP: long at "
       "10:30, held to the close.", N, pr, pr, ex, ex, pr, "132.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:00": 0, "10:30": 1, "15:30": 1})
ds = {"10:00": dc("129.94", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 29), (tp3("132.10", "129.90", "129.94"), 1, 1)),
                  window_dates=WIN, passed_over=[]),
      "10:30": dc("129.93", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 29), (tp3("132.10", "129.90", "129.94"), 1, 1),
                     ("131.00", 1, 29), (tp3("131.10", "129.80", "129.93"), 1, 1)),
                  window_dates=WIN, passed_over=[])}
f.case("lower band", "As above, mirrored.",
       {T: day(("09:30", "09:58", "132.00", 1000), ("10:00", "10:28", "131.00", 1),
               ("10:32", "15:58", "129.00", 1), bars={
                   "09:59": ["132.00", "132.10", "129.90", "129.94", 1],
                   "10:29": ["131.00", "131.10", "129.80", "129.93", 1],
                   "10:30": ["129.90", "130.00", "129.70", "129.75", 1],
                   "10:31": ["129.80", "129.90", "129.40", "129.50", 1],
                   "15:59": ["129.00", "129.10", "127.80", "128.00", 1]})}, closes=c, kinds=k)
pr = [(-1, "10:29", "129.93", "15:59", "128.00", "scheduled")]
ex = [(-1, "10:31", "129.80", "15:59", "128.00", "scheduled")]
a = {"10:00": (0, "none"), "10:30": (0, "open_short")}
eleven(f, "LB = 132 x 63/64 = 129.9375. 129.94 is inside, 129.93 is below and below VWAP: short "
       "at 10:30, held to the close.", N, pr, pr, ex, ex, pr, "132.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:00": 0, "10:30": -1})

# ================================================================ B-2

f = fixture("B-2", "Gap up; gap down")
c = with_close(STD, d16="130.00")
N = counts("132.00", c, P=757, P2=1527, X2=757, C=758, CP2=1292, CM2=1331)
f.case("gap up", "Previous close 130.00, open 132.00. 132.50 at 10:00 is above a band built on "
       "130.00 (132.03125); 129.50 at 10:30 is below a band built on 132.00 (129.9375). "
       + CODE_NOTE,
       {T: day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "132.50", 1),
               ("10:00", "10:28", "132.00", 1), ("10:29", "10:29", "129.50", 1),
               ("10:30", "10:58", "132.00", 1), ("10:59", "10:59", "134.50", 1),
               ("11:00", "11:00", "134.60", 1), ("11:01", "15:58", "134.70", 1),
               ("15:59", "15:59", "135.50", 1))}, closes=c)
ds = {"10:00": dc("132.50", S64, "132.00", "130.00", vw(("132.00", 1000, 29), ("132.50", 1, 1))),
      "10:30": dc("129.50", S64, "132.00", "130.00",
                  vw(("132.00", 1000, 29), ("132.50", 1, 1), ("132.00", 1, 29), ("129.50", 1, 1))),
      "11:00": dc("134.50", S64, "132.00", "130.00",
                  vw(("132.00", 1000, 29), ("132.50", 1, 1), ("132.00", 1, 58),
                     ("129.50", 1, 1), ("134.50", 1, 1)))}
pr = [(1, "10:59", "134.50", "15:59", "135.50", "scheduled")]
ex = [(1, "11:01", "134.70", "15:59", "135.50", "scheduled")]
a = {"10:00": (0, "none"), "10:30": (0, "none"), "11:00": (0, "open_long")}
eleven(f, "UB = max(132, 130) x 65/64 = 134.0625; LB = min(132, 130) x 63/64 = 127.96875. Nothing "
       "at 10:00 or 10:30; long at 11:00.", N, pr, pr, ex, ex, pr, "130.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:00": 0, "10:30": 0, "11:00": 1})
c = with_close(STD, d16="134.00")
N_DN = N = counts("132.00", c, P=757, P2=1237, X2=757, C=758, CP2=1292, CM2=1160)
f.case("gap down", "Previous close 134.00, open 132.00. 135.00 at 10:00 is above a band built on "
       "132.00 (134.0625); 131.50 at 10:30 is below a band built on 134.00 (131.90625).",
       {T: day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "135.00", 1),
               ("10:00", "10:28", "132.00", 1), ("10:29", "10:29", "131.50", 1),
               ("10:30", "10:58", "132.00", 1), ("10:59", "10:59", "129.50", 1),
               ("11:00", "11:00", "129.40", 1), ("11:01", "15:58", "129.30", 1),
               ("15:59", "15:59", "128.50", 1))}, closes=c)
ds = {"10:00": dc("135.00", S64, "134.00", "132.00", vw(("132.00", 1000, 29), ("135.00", 1, 1))),
      "10:30": dc("131.50", S64, "134.00", "132.00",
                  vw(("132.00", 1000, 29), ("135.00", 1, 1), ("132.00", 1, 29), ("131.50", 1, 1))),
      "11:00": dc("129.50", S64, "134.00", "132.00",
                  vw(("132.00", 1000, 29), ("135.00", 1, 1), ("132.00", 1, 58),
                     ("131.50", 1, 1), ("129.50", 1, 1)))}
pr = [(-1, "10:59", "129.50", "15:59", "128.50", "scheduled")]
ex = [(-1, "11:01", "129.30", "15:59", "128.50", "scheduled")]
a = {"10:00": (0, "none"), "10:30": (0, "none"), "11:00": (0, "open_short")}
eleven(f, "UB = max(132, 134) x 65/64 = 136.09375; LB = min(132, 134) x 63/64 = 129.9375. Nothing "
       "at 10:00 or 10:30; short at 11:00.", N, pr, pr, ex, ex, pr, "134.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:00": 0, "10:30": 0, "11:00": -1})

# ================================================================ B-3

f = fixture("B-3", "Band crossed at 10:17 and held")
f.case("crossed at 10:17", "The price leaves the band at bar 10:17 and stays outside. Each bar "
       "around the decision has its own price. " + CODE_NOTE,
       {T: day(("09:30", "10:16", "132.00", 1000), ("10:17", "10:28", "134.50", 1),
               ("10:29", "10:29", "135.00", 1), ("10:30", "10:30", "135.10", 1),
               ("10:31", "15:58", "135.20", 1), ("15:59", "15:59", "136.00", 1))})
ds = {"10:00": dc("132.00", S64, "132.00", "132.00", F(132)),
      "10:30": dc("135.00", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 47), ("134.50", 1, 12), ("135.00", 1, 1)))}
pr = [(1, "10:29", "135.00", "15:59", "136.00", "scheduled")]
ex = [(1, "10:31", "135.20", "15:59", "136.00", "scheduled")]
a = {"10:00": (0, "none"), "10:30": (0, "open_long")}
eleven(f, "UB = 132 x 65/64 = 134.0625. The first decision after 10:17 is 10:30, so the entry is "
       "there and at its price (135.00, or the open of bar 10:31 at E1), not at 134.50. "
       + HOLD_TXT, N_STD, pr, pr, ex, ex, pr, "132.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:00": 0, "10:30": 1})

# ================================================================ B-4

f = fixture("B-4", "Outside at 10:30, inside at 10:42, outside at 11:00")
f.case("inside between two decisions", "Bars 10:42 to 10:58 trade at 131.50: inside the band and "
       "below VWAP. No decision falls there. " + CODE_NOTE,
       {T: day(("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
               ("10:30", "10:30", "135.10", 1), ("10:31", "10:41", "135.20", 1),
               ("10:42", "10:58", "131.50", 1), ("10:59", "10:59", "134.80", 1),
               ("11:00", "15:58", "135.50", 1), ("15:59", "15:59", "136.50", 1))})
ds = {"10:30": dc("135.00", S64, "132.00", "132.00", vw(("132.00", 1000, 59), ("135.00", 1, 1))),
      "11:00": dc("134.80", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 11),
                     ("131.50", 1, 17), ("134.80", 1, 1)))}
pr = [(1, "10:29", "135.00", "15:59", "136.50", "scheduled")]
ex = [(1, "10:31", "135.20", "15:59", "136.50", "scheduled")]
a = {"10:30": (0, "open_long"), "11:00": (1, "none")}
eleven(f, "UB = 134.0625. Long at 10:30; at 11:00 the price is 134.80, above the band and VWAP. "
       "Stops are read at decisions only, so the move at 10:42 closes nothing: one trade, held to "
       "the close.", N_STD, pr, pr, ex, ex, pr, "132.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:30": 1, "11:00": 1})

# ================================================================ B-5

f = fixture("B-5", "Above the band, below VWAP")
P5 = ["135.00", "135.50", "135.20", "136.00", "135.60", "135.30",
      "134.80", "135.90", "136.20", "136.50", "135.40", "135.80"]
Q5 = ["135.10", "135.60", "135.30", "136.10", "135.70", "135.40",      # bar after each + 1
      "134.90", "136.00", "136.30", "136.60", "135.50", "135.90"]
M5 = ["135.05", "135.55", "135.25", "136.05", "135.65", "135.35",      # the bar at each tau
      "134.85", "135.95", "136.25", "136.55", "135.45", "135.85"]
seg = [("09:30", "09:30", "132.00", 1000), ("09:31", "09:58", "140.00", 100000)]
for i, m in enumerate(DEC_BARS):
    t0 = ff.t2m(m)
    end = ff.m2t(t0 + 29) if i < 11 else "15:58"
    seg += [(m, m, P5[i], 1), (ff.m2t(t0 + 1), ff.m2t(t0 + 1), M5[i], 1),
            (ff.m2t(t0 + 2), end, Q5[i], 1)]
seg.append(("15:59", "15:59", "137.00", 1))
f.case("above the band, below VWAP", "Heavy volume at 140.00 before 10:00 keeps VWAP near 140 for "
       "the whole day. Every decision price lies between 134.80 and 136.50, above the band. "
       + CODE_NOTE, {T: day(*seg)})
ds = {"10:00": dc("135.00", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 1), ("140.00", 100000, 28), ("135.00", 1, 1))),
      "10:30": dc("135.50", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 1), ("140.00", 100000, 28), ("135.00", 1, 1),
                     ("135.05", 1, 1), ("135.10", 1, 28), ("135.50", 1, 1)))}
plain = {}
for i, tau in enumerate(["11:00", "11:30", "12:00", "12:30", "13:00", "13:30", "14:00", "14:30",
                         "15:00", "15:30"]):
    plain[tau] = {"p": F(P5[i + 2]), "sigma": S64, "UB": F("134.0625"), "LB": F("129.9375"),
                  "band_window_status": "complete"}
ds.update(plain)
b1 = [(1, "09:59", "135.00", "10:29", "135.50", "signal"),
      (1, "10:59", "135.20", "11:29", "136.00", "signal"),
      (1, "11:59", "135.60", "12:29", "135.30", "signal"),
      (1, "12:59", "134.80", "13:29", "135.90", "signal"),
      (1, "13:59", "136.20", "14:29", "136.50", "signal"),
      (1, "14:59", "135.40", "15:29", "135.80", "signal")]
tx = [(1, "10:01", "135.10", "10:31", "135.60", "signal"),
      (1, "11:01", "135.30", "11:31", "136.10", "signal"),
      (1, "12:01", "135.70", "12:31", "135.40", "signal"),
      (1, "13:01", "134.90", "13:31", "136.00", "signal"),
      (1, "14:01", "136.30", "14:31", "136.60", "signal"),
      (1, "15:01", "135.50", "15:31", "135.90", "signal")]
op, cl = (0, "open_long"), (1, "close")
alt = {"10:00": op, "10:30": cl, "11:00": op, "11:30": cl, "12:00": op, "12:30": cl,
       "13:00": op, "13:30": cl, "14:00": op, "14:30": cl, "15:00": op, "15:30": cl}
flat = {t: (0, "none") for t in alt}
hold = dict({t: (1, "none") for t in alt}, **{"10:00": op})
eleven(f, "UB = 134.0625, VWAP about 139.997. B0 reads the band only: long at 10:00, held. The "
       "B1-paper rule enters on the band only; at the next decision the long stop max(UB, VWAP) is "
       "above the price, so it closes, may not re-enter at that decision, and enters again at the "
       "next: six trades. The B1-code rule needs the price above VWAP too: no trade.",
       N_STD, [(1, "09:59", "135.00", "15:59", "137.00", "scheduled")], b1, tx, [], [],
       "132.00", ds, {"b0": hold, "b1": alt, "tx": alt, "kx": flat}, {"10:00": 0, "10:30": 0})

# ================================================================ B-6

f = fixture("B-6", "Above the upper band at 11:00, below the lower at 11:30")
f.case("long to short", "One decision price above the upper band, the next below the lower. "
       + CODE_NOTE,
       {T: day(("09:30", "10:58", "132.00", 1000), ("10:59", "10:59", "135.00", 1),
               ("11:00", "11:00", "135.10", 1), ("11:01", "11:28", "135.20", 1),
               ("11:29", "11:29", "129.00", 1), ("11:30", "11:30", "128.90", 1),
               ("11:31", "15:58", "128.80", 1), ("15:59", "15:59", "128.00", 1))})
v11 = vw(("132.00", 1000, 89), ("135.00", 1, 1))
v1130 = vw(("132.00", 1000, 89), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28),
           ("129.00", 1, 1))
ds = {"11:00": dc("135.00", S64, "132.00", "132.00", v11),
      "11:30": dc("129.00", S64, "132.00", "132.00", v1130)}
pr6 = [(1, "10:59", "135.00", "11:29", "129.00", "signal"),
       (-1, "11:29", "129.00", "15:59", "128.00", "scheduled")]
ex6 = [(1, "11:01", "135.20", "11:31", "128.80", "signal"),
       (-1, "11:31", "128.80", "15:59", "128.00", "scheduled")]
a = {"11:00": (0, "open_long"), "11:30": (1, "reverse_to_short")}
eleven(f, "UB = 134.0625, LB = 129.9375. Long at 11:00. At 11:30 the price is below LB and VWAP: "
       "the long is closed and a short opened at the same decision, two orders with a commission "
       "each (F-B6). In B1-paper the stop closes the long first, and an entry in the other "
       "direction is allowed.", N_STD, pr6, pr6, ex6, ex6, pr6, "132.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {"11:00": 1, "11:30": -1})
tr = [te(r, 757) for r in ex6]
f.run(EXEC, r_exec(), "The three orders of the same runs: open long, then at 11:30 the closing "
      "order first and the opening order second, both at the open of bar 11:31.", tr,
      {T: ses(tr, SX)}, orders=[order("open", 1, 757, "11:00", ("11:01", "135.20")),
                                order("close", 1, 757, "11:30", ("11:31", "128.80")),
                                order("open", -1, 757, "11:30", ("11:31", "128.80"))])
f.case("short to long", "Mirrored.",
       {T: day(("09:30", "10:58", "132.00", 1000), ("10:59", "10:59", "129.00", 1),
               ("11:00", "11:00", "128.90", 1), ("11:01", "11:28", "128.80", 1),
               ("11:29", "11:29", "135.00", 1), ("11:30", "11:30", "135.10", 1),
               ("11:31", "15:58", "135.20", 1), ("15:59", "15:59", "136.00", 1))})
ds = {"11:00": dc("129.00", S64, "132.00", "132.00", vw(("132.00", 1000, 89), ("129.00", 1, 1))),
      "11:30": dc("135.00", S64, "132.00", "132.00",
                  vw(("132.00", 1000, 89), ("129.00", 1, 1), ("128.90", 1, 1),
                     ("128.80", 1, 28), ("135.00", 1, 1)))}
pr = [(-1, "10:59", "129.00", "11:29", "135.00", "signal"),
      (1, "11:29", "135.00", "15:59", "136.00", "scheduled")]
ex = [(-1, "11:01", "128.80", "11:31", "135.20", "signal"),
      (1, "11:31", "135.20", "15:59", "136.00", "scheduled")]
a = {"11:00": (0, "open_short"), "11:30": (-1, "reverse_to_long")}
eleven(f, "Short at 11:00 below LB, long at 11:30 above UB, as two orders.", N_STD, pr, pr, ex, ex,
       pr, "132.00", ds, {"b0": a, "b1": a, "tx": a, "kx": a}, {"11:00": -1, "11:30": 1})

# ================================================================ B-7

f = fixture("B-7", "Close exactly on the band; exactly on VWAP")
c = with_close(STD, d16="128.00")
N = counts("128.00", c, P=781, P2=1408, X2=781, C=781, CP2=1332, CM2=1251)
B7 = ("Open and previous close are 128.00 and every move is 1/64, so UB = 130.00 and LB = 126.00 "
      "exactly, in decimals and in doubles. ")
f.case("flat, on each band and on VWAP", B7 + "10:00 closes on UB, 10:30 on LB, 11:00 on VWAP "
       "(inside the band). " + CODE_NOTE,
       {T: day(("09:30", "15:59", "128.00", 1000), ("09:59", "09:59", "130.00", 1000),
               ("10:29", "10:29", "126.00", 1000))}, closes=c)
ds = {"10:00": dc("130.00", S64, "128.00", "128.00", vw(("128.00", 1000, 29), ("130.00", 1000, 1))),
      "10:30": dc("126.00", S64, "128.00", "128.00", F(128)),
      "11:00": dc("128.00", S64, "128.00", "128.00", F(128))}
a = {t: (0, "none") for t in ds}
eleven(f, "Comparisons are strict: 130.00 is not above UB, 126.00 is not below LB, and a price "
       "inside the band opens nothing. No entry in any file.", N, [], [], [], [], [], "128.00", ds,
       {"b0": a, "b1": a, "tx": a, "kx": a}, {t: 0 for t in ds})
f.case("long held, on the upper band", B7 + "Long at 10:00 at 131.00. Every later decision price "
       "is 130.00 = UB, above VWAP.",
       {T: day(("09:30", "09:58", "128.00", 1000), ("09:59", "09:59", "131.00", 1),
               ("10:00", "10:00", "131.10", 1), ("10:01", "10:28", "131.20", 1),
               ("10:29", "10:29", "130.00", 1), ("10:30", "10:30", "130.10", 1),
               ("10:31", "10:31", "130.20", 1), ("10:32", "15:58", "130.00", 1),
               ("15:59", "15:59", "132.00", 1))}, closes=c)
ds = {"10:00": dc("131.00", S64, "128.00", "128.00", vw(("128.00", 1000, 29), ("131.00", 1, 1))),
      "10:30": dc("130.00", S64, "128.00", "128.00",
                  vw(("128.00", 1000, 29), ("131.00", 1, 1), ("131.10", 1, 1), ("131.20", 1, 28),
                     ("130.00", 1, 1))),
      "11:00": dc("130.00", S64, "128.00", "128.00",
                  vw(("128.00", 1000, 29), ("131.00", 1, 1), ("131.10", 1, 1), ("131.20", 1, 28),
                     ("130.00", 1, 1), ("130.10", 1, 1), ("130.20", 1, 1), ("130.00", 1, 28)))}
hp = [(1, "09:59", "131.00", "15:59", "132.00", "scheduled")]
hx = [(1, "10:01", "131.20", "15:59", "132.00", "scheduled")]
h = {"10:00": (0, "open_long"), "10:30": (1, "none"), "11:00": (1, "none")}
z = {"10:00": (0, "open_long"), "10:30": (1, "close"), "11:00": (0, "none")}
eleven(f, "At 10:30 the price equals UB. B0: not below LB, unchanged. B1-paper and .text: the stop "
       "is max(130.00, VWAP) = 130.00 and 130.00 < 130.00 is false, so the long is held to the "
       "close. Code files and .code: 130.00 > 130.00 is false, the signal is 0 and the long is "
       "closed.", N, hp, hp, hx, [(1, "10:01", "131.20", "10:31", "130.20", "signal")],
       [(1, "09:59", "131.00", "10:29", "130.00", "signal")], "128.00", ds,
       {"b0": h, "b1": h, "tx": h, "kx": z}, {"10:00": 1, "10:30": 0, "11:00": 0})
f.case("short held, on the lower band", B7 + "Mirrored: short at 10:00 at 125.00, then 126.00 = LB.",
       {T: day(("09:30", "09:58", "128.00", 1000), ("09:59", "09:59", "125.00", 1),
               ("10:00", "10:00", "124.90", 1), ("10:01", "10:28", "124.80", 1),
               ("10:29", "10:29", "126.00", 1), ("10:30", "10:30", "125.90", 1),
               ("10:31", "10:31", "125.80", 1), ("10:32", "15:58", "126.00", 1),
               ("15:59", "15:59", "124.00", 1))}, closes=c)
ds = {"10:00": dc("125.00", S64, "128.00", "128.00", vw(("128.00", 1000, 29), ("125.00", 1, 1))),
      "10:30": dc("126.00", S64, "128.00", "128.00",
                  vw(("128.00", 1000, 29), ("125.00", 1, 1), ("124.90", 1, 1), ("124.80", 1, 28),
                     ("126.00", 1, 1)))}
hp = [(-1, "09:59", "125.00", "15:59", "124.00", "scheduled")]
hx = [(-1, "10:01", "124.80", "15:59", "124.00", "scheduled")]
h = {"10:00": (0, "open_short"), "10:30": (-1, "none")}
z = {"10:00": (0, "open_short"), "10:30": (-1, "close")}
eleven(f, "At 10:30 the price equals LB. B0 unchanged. B1-paper and .text: the short stop is "
       "min(126.00, VWAP) = 126.00 and 126.00 > 126.00 is false: held. Code files and .code: "
       "signal 0, closed.", N, hp, hp, hx, [(-1, "10:01", "124.80", "10:31", "125.80", "signal")],
       [(-1, "09:59", "125.00", "10:29", "126.00", "signal")], "128.00", ds,
       {"b0": h, "b1": h, "tx": h, "kx": z}, {"10:00": -1, "10:30": 0})
f.case("long held, on VWAP", B7 + "All bars have the same volume. Over bars 09:30 to 10:29 the "
       "distances from 131.00 sum to 29 x (-3) + 1 + 28 x 3 + 2 + 0 = 0, so VWAP at 10:30 is "
       "131.00 exactly. Later bars are at 131.00, or at 131.50 and 130.50 once each, so it stays "
       "there at every decision.",
       {T: day(("09:30", "09:58", "128.00", 1000), ("09:59", "09:59", "132.00", 1000),
               ("10:00", "10:27", "134.00", 1000), ("10:28", "10:28", "133.00", 1000),
               ("10:29", "10:30", "131.00", 1000), ("10:31", "10:31", "131.50", 1000),
               ("10:32", "10:32", "130.50", 1000), ("10:33", "15:58", "131.00", 1000),
               ("15:59", "15:59", "135.00", 1000))}, closes=c)
ds = {"10:00": dc("132.00", S64, "128.00", "128.00", vw(("128.00", 1000, 29), ("132.00", 1000, 1))),
      "10:30": dc("131.00", S64, "128.00", "128.00", F(131)),
      "11:00": dc("131.00", S64, "128.00", "128.00", F(131))}
hp = [(1, "09:59", "132.00", "15:59", "135.00", "scheduled")]
hx = [(1, "10:01", "134.00", "15:59", "135.00", "scheduled")]
h = {"10:00": (0, "open_long"), "10:30": (1, "none"), "11:00": (1, "none")}
z = {"10:00": (0, "open_long"), "10:30": (1, "close"), "11:00": (0, "none")}
eleven(f, "At 10:30 the price is above UB = 130.00 and equals VWAP = 131.00. B1-paper and .text: "
       "the stop is max(130, 131) = 131.00 and 131.00 < 131.00 is false: held. B0 reads no VWAP: "
       "held. Code files and .code: 131.00 > 131.00 is false, signal 0, closed; the same tie at "
       "every later decision keeps them flat.", N, hp, hp, hx,
       [(1, "10:01", "134.00", "10:31", "131.50", "signal")],
       [(1, "09:59", "132.00", "10:29", "131.00", "signal")], "128.00", ds,
       {"b0": h, "b1": h, "tx": h, "kx": z}, {"10:00": 1, "10:30": 0, "11:00": 0})
f.case("flat, above the band and exactly on VWAP", B7 + "Bars 09:30 and 09:31 are at 128.00 and "
       "134.00, every other at 131.00, with equal volume: VWAP is 131.00 at every decision and so "
       "is the price, above UB.",
       {T: day(("09:30", "09:30", "128.00", 1000), ("09:31", "09:31", "134.00", 1000),
               ("09:32", "15:58", "131.00", 1000), ("15:59", "15:59", "133.00", 1000))}, closes=c)
ds = {"10:00": dc("131.00", S64, "128.00", "128.00", F(131)),
      "10:30": dc("131.00", S64, "128.00", "128.00", F(131))}
h = {"10:00": (0, "open_long"), "10:30": (1, "none")}
z = {"10:00": (0, "none"), "10:30": (0, "none")}
eleven(f, "The files that compare with VWAP at entry (.code and the code files) open nothing: "
       "131.00 > 131.00 is false. B0-paper and the B1-paper rule compare only with the band at "
       "entry (SPEC 4.2), and 131.00 > 130.00. See the question recorded in this fixture.", N,
       [(1, "09:59", "131.00", "15:59", "133.00", "scheduled")],
       [(1, "09:59", "131.00", "15:59", "133.00", "scheduled")],
       [(1, "10:01", "131.00", "15:59", "133.00", "scheduled")], [], [], "128.00", ds,
       {"b0": h, "b1": h, "tx": h, "kx": z}, {"10:00": 0, "10:30": 0})
f.q("VAL B-7 says 'No entry in any file' for a close exactly on VWAP, and SPEC 4.1 (F-B3) says a "
    "close exactly on a band or on VWAP gives no signal. SPEC 4.2 gives B0-paper and B1-paper an "
    "entry that compares with the band only. For a price above UB and exactly on VWAP the two "
    "disagree: (a) 4.2 and VAL B-5, where B1-paper enters even below VWAP: B0-paper, B1-paper, "
    "B2-paper and .text open a long; (b) the words of B-7 and F-B3: no file does. The last case "
    "is written for (a), because an entry rule that never reads VWAP cannot tie with it. In the "
    "first case the VWAP tie lies inside the band and both readings agree.")

# ================================================================ B-8

f = fixture("B-8", "Fewer than 14 prior sessions")
K8 = ["loud"] + ["up", "down"] * 6                       # days 1 to 13
d14 = day(("09:30", "09:58", "128.00", 1000), ("09:59", "15:59", "136.00", 1))
d15 = day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "138.70", 1),
          ("10:00", "10:00", "138.80", 1), ("10:01", "10:28", "138.90", 1),
          ("10:29", "10:29", "139.50", 1), ("10:30", "10:30", "139.60", 1),
          ("10:31", "15:58", "139.70", 1), ("15:59", "15:59", "140.50", 1))
f.case("sessions 14 and 15 of the data", "The data hold 15 sessions. Session 14 has 13 before it, "
       "session 15 has 14. Both break out. Session 14 is itself a wide day (8/128 = 1/16 at every "
       "decision bar). The moves of days 1, 2 to 13 and 14 are 1/32, 1/64 and 1/16.",
       {D[14]: d14, D[15]: d15}, cal=15, closes=STD[:13], kinds=K8)
W15 = [D[k] for k in (14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)]
sp = (F(1, 32) + 12 * F(1, 64) + F(1, 16)) / 14          # 9/448, days 1 to 14
sc = (12 * F(1, 64) + F(1, 16)) / 13                     # 1/52, days 2 to 14
v10 = vw(("132.00", 1000, 29), ("138.70", 1, 1))
v1030 = vw(("132.00", 1000, 29), ("138.70", 1, 1), ("138.80", 1, 1), ("138.90", 1, 28),
           ("139.50", 1, 1))
ds = {"10:00": dc("138.70", sp, "136.00", "132.00", v10, W15, window_dates=W15, passed_over=[]),
      "10:30": dc("139.50", sp, "136.00", "132.00", v1030, W15, window_dates=W15, passed_over=[])}
dsc = {"10:00": dc("138.70", sc, "136.00", "132.00", v10, W15[:13]),
       "10:30": dc("139.50", sc, "136.00", "132.00", v1030, W15[:13])}
a = {"10:00": (0, "none"), "10:30": (0, "open_long")}
sh = is_floor(757, 100000, 1, "132.00")
w = ("Session 14 has 13 earlier sessions: insufficient_history, a warm-up session, no order. "
     "Session 15 has 14. Its average move is (1/32 + 12/64 + 1/16)/14 = 9/448 and UB = 136 x "
     "457/448 = 138.7321, so 138.70 at 10:00 is inside and 139.50 at 10:30 is above. 757 = "
     "floor(100000/132). ")
cell1 = {"class": "complete", "n_sessions": 1, "n_priced": 1, "n_unpriced": 0, "n_warmup": 1}
row = (1, "10:29", "139.50", "15:59", "140.50", "scheduled")
for s_, vv in (("B0-paper", False), ("B1-paper", True)):
    tr = [tp(row, sh, D[15])]
    f.run([s_], r_paper(D[14]), w, tr, {D[14]: WARM, D[15]: ses(tr, Oday=132, PC=136)},
          {D[15]: acted(ds, a, vv)}, cell=cell1)
tr = [te((1, "10:31", "139.70", "15:59", "140.50", "scheduled"), sh, D[15])]
f.run(X1, r_exec(D[14]), w, tr, {D[14]: WARM, D[15]: ses(tr, SX)}, {D[15]: acted(ds, a)}, cell=cell1)
cell0 = {"class": "complete", "n_sessions": 0, "n_priced": 0, "n_unpriced": 0, "n_warmup": 2}
w2 = ("Session 14: 13 sessions for the band and 13 closes. Session 15: 14 sessions for the band, "
      "but 14 closes where the volatility needs 15. Both are warm-up sessions: no order. ")
w14 = dict(WARM, vol_window_status="insufficient_history", sigma_d=None)
f.run(["B2-paper"], r_paper(D[14]), w2, [], {D[14]: w14, D[15]: w14},
      cell={"n_sessions": 0, "n_priced": 0, "n_unpriced": 0, "n_warmup": 2})
f.run(X2, r_exec(D[14]), w2, [], {D[14]: w14, D[15]: w14}, orders=[],
      cell={"n_sessions": 0, "n_priced": 0, "n_unpriced": 0, "n_warmup": 2})
wc = ("Day 14 of the file is skipped: 12 observations, and 13 are needed. Day 15 is the first day "
      "traded, with the 13 moves of days 2 to 14 (day 1 has none): (12/64 + 1/16)/13 = 1/52, UB = "
      "136 x 53/52 = 138.6154. 138.70 at 10:00 is above it, so the code file enters at 10:00, half "
      "an hour before the paper file. Row 14 was never written: the size is read from the "
      "starting capital. ")
SKIP = {"literal_row": "skipped", "literal_input_status": "resolved", "literal_aum_source": None,
        "shares": None, "net": None, "ret": None, "aum": 100000, "flags": []}
row = (1, "09:59", "138.70", "15:59", "140.50", "scheduled")
for specs, n, b2 in ((C1, is_round(758, 100000, 1, "132.00"), False),
                     (CODE[2:], is_round(3030, 100000, 4, "132.00"), True)):
    tr = [tc(row, n, D[15])]
    f.run(specs, R_CODE, wc + ("Volatility is undefined on day 15: size at 4x, 3030 = "
                               "round(400000/132)." if b2 else "758 = round(100000/132)."), tr,
          {D[1]: {"literal_row": "not_in_loop", "literal_input_status": None, "ret": None,
                  "aum": 100000},
           D[2]: SKIP, D[14]: SKIP,
           D[15]: cses(tr, n, "132.00", "136.00", src="unwritten", b2=b2)},
          {D[15]: signals(dsc, {"10:00": 1, "10:30": 1})}, cell={"withheld": "F-B12", "class": None})

# ================================================================ B-9

f = fixture("B-9", "Half-day inside the window")
c = with_close(STD, d10="130.00")
N = counts("132.00", c, P=757, P2=1564, X2=757, C=758, CP2=1360, CM2=1372)
d10 = {"use": "up", "omit": ["13:00-15:59"]}             # bar 12:59 closes at 130.00
WSUB = [D[k] for k in (16, 15, 14, 13, 12, 11, 9, 8, 7, 6, 5, 4, 3, 2)]
PO = [[D[10], "absent_calendar"]]
NB = ("Session 10 (%s) closes at 13:00. It has a value at the decisions up to 13:00 (bar 12:59 "
      "exists) and none from 13:30 on. Its daily close is that of bar 12:59, so the volatility "
      "window of B2 has all 15 closes. " % D[10])
f.case("position open at 13:30", NB + CODE_NOTE, {D[10]: d10, T: day(
    ("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
    ("10:30", "10:30", "135.10", 1), ("10:31", "13:28", "135.20", 1),
    ("13:29", "13:29", "135.40", 1), ("13:30", "13:30", "135.50", 1),
    ("13:31", "15:58", "135.60", 1), ("15:59", "15:59", "136.50", 1))},
    early={10: "13:00"}, closes=c)
g13 = [("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 149)]
g1330 = [("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 178),
         ("135.40", 1, 1)]
g14 = g1330 + [("135.50", 1, 1), ("135.60", 1, 29)]
base = {"13:00": dc("135.20", S64, "132.00", "132.00", vw(*g13), window_dates=WIN, passed_over=[])}
ds = dict(base, **{
    "13:30": dc("135.40", S15, "132.00", "132.00", vw(*g1330), WSUB, st="substituted",
                window_dates=WSUB, passed_over=PO),
    "14:00": dc("135.60", S15, "132.00", "132.00", vw(*g14), WSUB, st="substituted",
                window_dates=WSUB, passed_over=PO)})
pr = [(1, "10:29", "135.00", "15:59", "136.50", "scheduled")]
ex = [(1, "10:31", "135.20", "15:59", "136.50", "scheduled")]
a = {"13:00": (1, "none"), "13:30": (1, "none"), "14:00": (1, "none")}
eleven(f, "W-substitute, and what the listings do. At 13:30 session 10 is passed over and session "
       "2 takes the 14th slot. That day moved 1/32, so the average is (13/64 + 1/32)/14 = 15/896 "
       "and UB = 132 x 911/896 = 134.2098. The long of 10:30 stays above it and is held.",
       N, pr, pr, ex, ex, pr, "132.00", ds, {"b0": a, "b1": a, "tx": a, "kx": a},
       {"13:00": 1, "13:30": 1, "14:00": 1})
CB, BU, HB = "closed_band_undefined", "band_undefined_market_fact", "held_band_undefined"
dss = dict(base, **{"13:30": noband("135.40", vw(*g1330)), "14:00": noband("135.60", vw(*g14))})
aex = {"13:00": (1, "none"), "13:30": (1, "close", [BU, CB]), "14:00": (0, "none", [BU])}
aho = {"13:00": (1, "none"), "13:30": (1, "none", [BU, HB]), "14:00": (1, "none", [BU, HB])}
b2x = {"vol_window_status": "complete", "sigma_d": N["sd"]}
wx = ("W-strict with strict_undefined_action = exit. The 14 sessions before t include the "
      "half-day, so from 13:30 there is no band. The long is closed by one order at 13:30 and "
      "nothing is opened later; the session is priced. ")
rp, rx = (1, "10:29", "135.00", "13:29", "135.40", "signal"), \
         (1, "10:31", "135.20", "13:31", "135.60", "signal")
for s_, n, t_ in (("B0-paper", 757, "tP"), ("B1-paper", 757, "tP"), ("B2-paper", 1564, "tP2")):
    tr = [tp(rp, n, flags=[CB])]
    f.run([s_], r_paper(window_rule="W-strict"), wx + N[t_] + ".", tr,
          {T: ses(tr, [BU, CB], **(b2x if s_ == "B2-paper" else {}))},
          {T: acted(dss, aex, s_ != "B0-paper")})
tr = [te(rx, 757, flags=[CB])]
f.run(EXEC, r_exec(window_rule="W-strict"), wx, tr, {T: ses(tr, [BU, CB])}, {T: acted(dss, aex)},
      orders=[order("open", 1, 757, "10:30", ("10:31", "135.20")),
              order("close", 1, 757, "13:30", ("13:31", "135.60"))])
wh = ("W-strict with strict_undefined_action = hold: no order, no stop check and no entry check "
      "from 13:30 on; the scheduled exit closes the position. ")
for s_, n in (("B0-paper", 757), ("B1-paper", 757), ("B2-paper", 1564)):
    tr = [tp(pr[0], n)]
    f.run([s_], r_paper(window_rule="W-strict", strict_undefined_action="hold"), wh, tr,
          {T: ses(tr, [BU, HB])}, {T: acted(dss, aho, s_ != "B0-paper")})
tr = [te(ex[0], 757)]
f.run(EXEC, r_exec(window_rule="W-strict", strict_undefined_action="hold"), wh, tr,
      {T: ses(tr, [BU, HB] + SX)}, {T: acted(dss, aho)},
      orders=[order("open", 1, 757, "10:30", ("10:31", "135.20"))])
f.case("flat at 13:30", NB + "Nothing happens before 13:30. At 13:30 the price is 134.15, between "
       "the band of 14 ordinary days (134.0625) and the band of the substituted window "
       "(134.2098); at 14:00 it is above both.", {D[10]: d10, T: day(
           ("09:30", "13:28", "132.00", 1000), ("13:29", "13:58", "134.15", 1),
           ("13:59", "13:59", "135.00", 1), ("14:00", "14:00", "135.10", 1),
           ("14:01", "15:58", "135.20", 1), ("15:59", "15:59", "136.00", 1))},
       early={10: "13:00"}, closes=c)
v1330 = vw(("132.00", 1000, 239), ("134.15", 1, 1))
v14 = vw(("132.00", 1000, 239), ("134.15", 1, 30), ("135.00", 1, 1))
base = {"13:00": dc("132.00", S64, "132.00", "132.00", F(132), window_dates=WIN, passed_over=[])}
ds = dict(base, **{
    "13:30": dc("134.15", S15, "132.00", "132.00", v1330, WSUB, st="substituted",
                window_dates=WSUB, passed_over=PO),
    "14:00": dc("135.00", S15, "132.00", "132.00", v14, WSUB, st="substituted",
                window_dates=WSUB, passed_over=PO)})
pr = [(1, "13:59", "135.00", "15:59", "136.00", "scheduled")]
ex = [(1, "14:01", "135.20", "15:59", "136.00", "scheduled")]
a = {"13:00": (0, "none"), "13:30": (0, "none"), "14:00": (0, "open_long")}
eleven(f, "W-substitute, and what the listings do. UB at 13:30 is 132 x 911/896 = 134.2098, so "
       "134.15 opens nothing; at 14:00 135.00 is above it: long.",
       N, pr, pr, ex, ex, pr, "132.00", ds, {"b0": a, "b1": a, "tx": a, "kx": a},
       {"13:00": 0, "13:30": 0, "14:00": 1})
dss = dict(base, **{"13:30": noband("134.15", v1330), "14:00": noband("135.00", v14)})
a = {"13:00": (0, "none"), "13:30": (0, "none", [BU]), "14:00": (0, "none", [BU])}
ws = "W-strict: no band from 13:30 on, so no position is opened. A known outcome: zero, priced."
f.run(["B0-paper"], r_paper(window_rule="W-strict"), ws, [], {T: ses([], [BU])},
      {T: acted(dss, a, False)})
f.run(["B1-paper"], r_paper(window_rule="W-strict"), ws, [], {T: ses([], [BU])}, {T: acted(dss, a)})
f.run(["B2-paper"], r_paper(window_rule="W-strict"), ws, [], {T: ses([], [BU], **b2x)},
      {T: acted(dss, a)})
f.run(EXEC, r_exec(window_rule="W-strict"), ws, [], {T: ses([], [BU])}, {T: acted(dss, a)}, orders=[])

# ================================================================ B-10

LH = [("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
      ("10:30", "10:30", "135.10", 1), ("10:31", "15:58", "135.20", 1),
      ("15:59", "15:59", "136.00", 1)]                   # long at 10:30, held to the close
LHp = (1, "10:29", "135.00", "15:59", "136.00", "scheduled")
LHx = (1, "10:31", "135.20", "15:59", "136.00", "scheduled")
VLH = {"10:30": vw(("132.00", 1000, 59), ("135.00", 1, 1)),
       "11:00": vw(("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 29))}
OK0 = {"p": F(132), "sigma": S64, "UB": F("134.0625"), "LB": F("129.9375"), "vwap": F(132),
       "band_window_status": "complete"}

f = fixture("B-10", "Known daily returns: three share counts")
c = with_close(STD, d1="126.00", d16="127.50")
N = counts("132.00", c, P=757, P2=1306, X2=757, C=758, CP2=1042, CM2=978)
VD = [D[k] for k in (16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2)]
f.case("three windows", "Daily closes of days 1 to 16: " + ", ".join(c) + ". The return of day 2 "
       "(126 to 131) is read by both listings and not by the paper; the return of day 16 (130.50 to "
       "127.50) by the paper and MATLAB and not by Python. No count is near a half. " + CODE_NOTE,
       {T: day(*LH)}, closes=c)
tr = [tp(LHp, 1306)]
vx = {"vol_window_status": "complete", "sigma_d": N["sd"], "vol_dates": VD}
f.run(["B2-paper"], r_paper(), "Closes of days 2 to 16, 14 returns, divisor 13. " + N["tP2"]
      + ". The quotient is 1306.87, so rounding instead of floor would give 1307. ", tr,
      {T: ses(tr, **vx)})
tr = [te(LHx, 1306)]
f.run(X2, r_exec(margin="M-maint-ref"), "The paper's window and floor; the cap 4.00 does not bind. "
      + N["tP2"] + ".", tr, {T: ses(tr, SX, **vx)})
tr = [te(LHx, 757)]
f.run(X2, r_exec(), "The same volatility; cap_d = 1.00 binds. " + N["tX2"] + ".", tr,
      {T: ses(tr, SX, **vx)})
for s_, n, k_, dv in (("B2-code-matlab", 978, "tCM2", "sm"), ("B2-code-py", 1042, "tCP2", "sp")):
    tr = [tc(LHp, n)]
    f.run([s_], R_CODE, N[k_] + ".", tr,
          {T: cses(tr, n, "132.00", "127.50", dvol=N[dv], b2=True)})
f.na(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"] + C1,
     "The share count of a B0 or B1 file does not read daily returns (SPEC 4.3).")

# ================================================================ B-11

f = fixture("B-11", "Too little history for the daily volatility")
K11 = KINDS[:14]
f.case("sessions 15, 16 and 17 of the data", "The data start 14 sessions before session 15. Each "
       "of the three sessions gives a signal at 10:30. Session 16 loses, so equity moves both ways.",
       {D[15]: day(*LH),
        D[16]: day(("09:30", "10:28", "136.00", 1000), ("10:29", "10:29", "139.50", 1),
                   ("10:30", "10:30", "139.60", 1), ("10:31", "15:58", "139.70", 1),
                   ("15:59", "15:59", "138.50", 1)),
        D[17]: day(("09:30", "10:28", "138.00", 1000), ("10:29", "10:29", "142.00", 1),
                   ("10:30", "10:30", "142.10", 1), ("10:31", "15:58", "142.20", 1),
                   ("15:59", "15:59", "143.00", 1))}, closes=STD[:14], kinds=K11)
c11 = STD[:14] + ["136.00", "138.50"]
sd16 = stdev(pick(c11, [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]), 13)
sd17 = stdev(pick(c11, VOL_PAPER), 13)
v02 = Decimal("0.02")
W16 = [D[k] for k in (15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2)]
s16 = (F(1, 32) + 12 * F(1, 64) + F(3, 132)) / 14        # 10:30: days 2, 3 to 14, 15
s17 = (12 * F(1, 64) + F(3, 132) + F("3.5") / 136) / 14  # 10:30: days 3 to 14, 15, 16
d16_ = {"10:30": dc("139.50", s16, "136.00", "136.00", vw(("136.00", 1000, 59), ("139.50", 1, 1)),
                    W16)}
d17_ = {"10:30": dc("142.00", s17, "138.50", "138.00", vw(("138.00", 1000, 59), ("142.00", 1, 1)),
                    WIN)}
a = {"10:30": (0, "open_long")}
r16p, r17p = (1, "10:29", "139.50", "15:59", "138.50", "scheduled"), \
             (1, "10:29", "142.00", "15:59", "143.00", "scheduled")
r16x, r17x = (1, "10:31", "139.70", "15:59", "138.50", "scheduled"), \
             (1, "10:31", "142.20", "15:59", "143.00", "scheduled")
w = ("Session 15 has 14 closes before it and 15 are needed: vol_window_status = "
     "insufficient_history, a warm-up session, no order, outside the evaluated sample. Session 16 "
     "has the closes of sessions 1 to 15: sd = %.8f. Session 17: sd = %.8f. " % (sd16, sd17))
cell = {"class": "complete", "n_sessions": 2, "n_priced": 2, "n_unpriced": 0, "n_warmup": 1}
W0 = dict(WARM, vol_window_status="insufficient_history", sigma_d=None, vol_dates=None)
vd16 = [D[k] for k in (15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1)]
n16 = is_floor(1016, 100000, F(v02 / sd16), "136.00")
t16 = tp(r16p, n16, D[16])
A17 = 100000 + t16["net"]
n17 = is_floor(1023, A17, F(v02 / sd17), "138.00")
t17 = tp(r17p, n17, D[17])
f.run(["B2-paper"], r_paper(D[15]), w + "%d = floor(100000 x %.5f / 136); %d = floor(%.4f x %.5f / "
      "138)." % (n16, v02 / sd16, n17, A17, v02 / sd17), [t16, t17],
      {D[15]: W0, D[16]: ses([t16], vol_window_status="complete", sigma_d=sd16, vol_dates=vd16),
       D[17]: ses([t17], A=A17, vol_window_status="complete", sigma_d=sd17, vol_dates=VD)},
      {D[16]: acted(d16_, a), D[17]: acted(d17_, a)}, cell=cell)
n16 = is_floor(735, 100000, 1, "136.00")
t16 = te(r16x, n16, D[16])
A17 = 100000 + t16["net"]
n17 = is_floor(718, A17, 1, "138.00")
t17 = te(r17x, n17, D[17])
assert v02 / sd16 > 1 and v02 / sd17 > 1
f.run(X2, r_exec(D[15]), w + "0.02/sd is above 1 on both, so cap_d = 1.00 sets the size: 735 = "
      "floor(100000/136), 718 = floor(%.4f/138)." % A17, [t16, t17],
      {D[15]: W0, D[16]: ses([t16], SX, vol_window_status="complete", sigma_d=sd16),
       D[17]: ses([t17], SX, A=A17, vol_window_status="complete", sigma_d=sd17)},
      {D[16]: acted(d16_, a), D[17]: acted(d17_, a)}, cell=cell,
      orders=[order("open", 1, 735, "10:30", ("10:31", "139.70"), date=D[16]),
              order("open", 1, 718, "10:30", ("10:31", "142.20"), date=D[17])])
for s_, vol, n17c in (("B2-code-py", stdev(pick(c11, VOL_PY), 13), 1001),
                      ("B2-code-matlab", stdev(pick(c11, VOL_MAT), 14), 1006)):
    n15 = is_round(3030, 100000, 4, "132.00")
    t15 = tc(LHp, n15, D[15])
    a16 = 100000 + t15["net"]
    n16 = is_round(3030, F(a16), 4, "136.00")
    t16 = tc(r16p, n16, D[16])
    a17 = a16 + t16["net"]
    is_round(n17c, F(a17), F(v02 / vol), "138.00")
    t17 = tc(r17p, n17c, D[17])
    f.run([s_], R_CODE, "Days 15 and 16 of the file have no volatility: size at 4x. 3030 = "
          "round(400000/132); %d = round(4 x %.4f / 136); on day 17 the listing's own window gives "
          "sd = %.8f and %d = round(%.4f x %.5f / 138)."
          % (n16, a16, vol, n17c, a17, v02 / vol), [t15, t16, t17],
          {D[14]: SKIP,
           D[15]: cses([t15], n15, "132.00", "131.40", src="unwritten", b2=True),
           D[16]: cses([t16], n16, "136.00", "136.00", A=a16, b2=True),
           D[17]: cses([t17], n17c, "138.00", "138.50", A=a17, dvol=vol, b2=True)},
          cell={"withheld": "F-B12", "class": None})
f.na(["B0-paper", "B1-paper", "B1-exec.text", "B1-exec.code"] + C1,
     "The file reads no daily volatility (SPEC 4.3, 4.9). The band history is fixture B-8.")

# ================================================================ B-12

f = fixture("B-12", "Ex-dividend day")
f.case("two dollars", "Raw previous close 134.00, open 132.00, dividend 2.00 with ex-date t. A "
       "dividend of 1.50 with ex-date %s, inside the history, changes nothing in t. " % D[8]
       + CODE_NOTE, {T: day(*LH)}, closes=with_close(STD, d16="134.00"),
       divs=[{"ex_date": D[8], "amount": "1.50"}, {"ex_date": T, "amount": "2.00"}])
ds = {"10:30": dc("135.00", S64, "134.00", "132.00", VLH["10:30"]),
      "11:00": dc("135.20", S64, "134.00", "132.00", VLH["11:00"])}
dk = {"10:30": dc("135.00", S64, "132.00", "132.00", VLH["10:30"]),
      "11:00": dc("135.20", S64, "132.00", "132.00", VLH["11:00"])}
n0 = {"10:30": (0, "none"), "11:00": (0, "none")}
n1 = {"10:30": (0, "open_long"), "11:00": (1, "none")}
eleven(f, "Paper files and .text: PC = 134.00, UB = 134 x 65/64 = 136.09375; 135.00 and 135.20 are "
       "inside, no trade. Code files and .code: PC = 134.00 - 2.00 = 132.00, UB = 134.0625: long at "
       "10:30. The daily closes in the volatility windows are raw.", N_DN, [], [], [], [LHx],
       [LHp], "134.00", ds, {"b0": n0, "b1": n0, "tx": n0, "kx": n1}, {"10:30": 1, "11:00": 1},
       decs_k=dk, decs_c=dk, pc_k="132.00", pc_c="132.00")

# ================================================================ B-13

f = fixture("B-13", "The 09:30 bar is missing")
d13 = day(*LH, bars={"09:31": ["132.00", "132.40", "131.90", "132.20", 1000]}, omit=["09:30"])
v13 = vw((tp3("132.40", "131.90", "132.20"), 1000, 1), ("132.00", 1000, 57), ("135.00", 1, 1))
LAB_IN = "literal, inputs unresolved"
LAB_EQ = "literal, equity from an unresolved session"
LIU = ["literal_input_unresolved"]
for cls, nm in (("G-notrade", "verified no-trade minute"), ("G-data", "data gap")):
    f.case(nm, "Bar 09:30 of t is absent, class %s. The first bar present is 09:31 and opens at "
           "132.00. " % cls + CODE_NOTE, {T: d13}, gaps=[[T, "09:30", cls]])
    if cls == "G-notrade":
        s_ = ses([], ["no_trade_opening_verified"], Oday=None)
        w = ("No bar 09:30, so no day open and no trading in the session (F-B1). The absence is a "
             "verified market fact: zero return, priced.")
    else:
        s_ = ses([], ["data_quality_unresolved"], status="unpriced", ctx=["opening_input"], Oday=None)
        w = ("No bar 09:30, so no order is modelled (F-B1). The cause is a data gap: no return is "
             "recorded.")
    f.run(PAPER, r_paper(), w, [], {T: s_})
    f.run(EXEC, r_exec(), w, [], {T: s_}, orders=[])
    st = "resolved" if cls == "G-notrade" else "unresolved"
    dcf = {"10:30": dc("135.00", S64, "132.00", "132.00", v13)}
    for specs, k_, dv in ((C1, "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm")):
        tr = [tc(LHp, N_STD[k_])]
        f.run(specs, R_CODE, "The listing takes the open of the first row present, bar 09:31, as the "
              "day's open: 132.00. It trades as usual; literal_input_status = %s. " % st
              + N_STD["t" + k_] + ".", tr,
              {T: cses(tr, N_STD[k_], "132.00", "132.00", dvol=N_STD[dv] if dv else None,
                       b2=bool(dv), status=st, labels=[LAB_IN] if st == "unresolved" else [])},
              {T: signals(dcf, {"10:30": 1})},
              cell={"withheld": "F-B12", "class": "incomplete" if st == "unresolved" else None})

# ================================================================ B-14

f = fixture("B-14", "Early-close session with later vendor bars")
f.case("t closes at 13:00", "The calendar closes t at 13:00. The vendor delivers bars to 15:59; the "
       "bars from 13:00 on hold other prices. " + CODE_NOTE,
       {T: day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "135.00", 1),
               ("10:00", "10:00", "135.10", 1), ("10:01", "12:58", "135.20", 1),
               ("12:59", "12:59", "136.00", 1), ("13:00", "13:58", "137.00", 1),
               ("13:59", "13:59", "129.00", 1), ("14:00", "14:00", "128.90", 1),
               ("14:01", "15:58", "128.80", 1), ("15:59", "15:59", "127.00", 1))},
       early={17: "13:00"})
g = [("132.00", 1000, 29), ("135.00", 1, 1), ("135.10", 1, 1)]
ds = {"10:00": dc("135.00", S64, "132.00", "132.00", vw(*g[:2])),
      "12:30": dc("135.20", S64, "132.00", "132.00", vw(*(g + [("135.20", 1, 149)]))),
      "13:00": dc("136.00", S64, "132.00", "132.00",
                  vw(*(g + [("135.20", 1, 178), ("136.00", 1, 1)]))),
      "14:00": dc("129.00", S64, "132.00", "132.00",
                  vw(*(g + [("135.20", 1, 178), ("136.00", 1, 1), ("137.00", 1, 59),
                            ("129.00", 1, 1)])))}
pr = [(1, "09:59", "135.00", "12:59", "136.00", "scheduled")]
ex = [(1, "10:01", "135.20", "12:59", "136.00", "scheduled")]
cf = [(1, "09:59", "135.00", "13:59", "129.00", "signal"),
      (-1, "13:59", "129.00", "15:59", "127.00", "scheduled")]
a = {"10:00": (0, "open_long"), "12:30": (1, "none")}
eleven(f, "Paper and -exec: the last decision is 12:30 (F-B7) and the position is closed at the "
       "close of bar 12:59, 136.00; the bars from 13:00 on are not regular bars. Code files know no "
       "calendar: they go on to 15:59, reverse at 14:00 and exit at 127.00.",
       N_STD, pr, pr, ex, ex, cf, "132.00", ds, {"b0": a, "b1": a, "tx": a, "kx": a},
       {"10:00": 1, "12:30": 1, "13:00": 1, "14:00": -1})

# ================================================================ B-15

f = fixture("B-15", "E0 against E1")
BAR15 = {"10:29": ["132.50", "135.40", "132.40", "135.00", 1],
         "10:30": ["135.10", "135.60", "134.90", "135.30", 1],
         "10:31": ["135.20", "135.90", "135.00", "135.70", 1],
         "11:59": ["136.00", "136.10", "132.80", "133.00", 1],
         "12:00": ["132.90", "133.10", "132.60", "132.70", 1],
         "12:01": ["132.80", "133.30", "132.50", "133.20", 1]}
f.case("two decisions", "Long at 10:30, closed at 12:00 (133.00 is inside the band and below the "
       "long stop). The bars around each decision have four different prices, so a fill from the "
       "wrong bar or the wrong field gives another result.",
       {T: day(("09:30", "10:28", "132.00", 1000), ("10:32", "11:58", "136.00", 1),
               ("12:02", "15:59", "132.50", 1), bars=BAR15)})
g = [("132.00", 1000, 59), (tp3("135.40", "132.40", "135.00"), 1, 1)]
ds = {"10:30": dc("135.00", S64, "132.00", "132.00", vw(*g)),
      "12:00": dc("133.00", S64, "132.00", "132.00",
                  vw(*(g + [(tp3("135.60", "134.90", "135.30"), 1, 1),
                            (tp3("135.90", "135.00", "135.70"), 1, 1), ("136.00", 1, 87),
                            (tp3("136.10", "132.80", "133.00"), 1, 1)])))}
a = {"10:30": (0, "open_long"), "12:00": (1, "close")}
e0 = (1, "10:30", "135.10", "12:00", "132.90", "signal")
e1 = (1, "10:31", "135.20", "12:01", "132.80", "signal")
for lvl, cost, rw in (("E0", "S1", e0), ("E1", "S1", e1), ("E1", "Gross", e1),
                      ("E1", "Paper cost", e1), ("E1", "S2", e1), ("E0", "Gross", e0)):
    tr = [te(rw, 757, lvl=lvl, cost=cost)]
    b = {"E0": ("10:30", "12:00"), "E1": ("10:31", "12:01")}[lvl]
    f.run(EXEC, r_exec(lvl=lvl, cost=cost),
          "%s, %s. The decisions read the bars ending at 10:30 and 12:00: 135.00 above UB = "
          "134.0625, then 133.00. The fills are the opens of bars %s and %s, never the decision "
          "bar's close (135.00, 133.00). 757 = floor(100000/132)." % (lvl, cost, b[0], b[1]), tr,
          {T: ses(tr)}, {T: acted(ds, a)},
          orders=[order("open", 1, 757, "10:30", (b[0], rw[2]), lvl=lvl),
                  order("close", 1, 757, "12:00", (b[1], rw[4]), lvl=lvl)])
f.na(PAPER + CODE, "The entry levels E0 and E1 are defined for -exec files only; paper and code files "
     "fill at the decision bar's own close (SPEC 4.4).")

# ================================================================ B-16

f = fixture("B-16", "Long cap and short cap differ")
sdc = stdev(pick(CALM, VOL_PAPER), 13)
lev = v02 / sdc
nl = is_floor(2825, 100000, F(lev), "132.00")
ns = is_floor(2522, 100000, F("3.33"), "132.00")
assert Decimal("3.33") < lev < 4
for nm, segs, rows, d1, d2 in (
        ("long to short", (("10:59", "10:59", "135.00", 1), ("11:00", "11:00", "135.10", 1),
                           ("11:01", "11:28", "135.20", 1), ("11:29", "11:29", "129.00", 1),
                           ("11:30", "11:30", "128.90", 1), ("11:31", "15:58", "128.80", 1),
                           ("15:59", "15:59", "128.00", 1)), ex6, "135.00", "129.00"),
        ("short to long", (("10:59", "10:59", "129.00", 1), ("11:00", "11:00", "128.90", 1),
                           ("11:01", "11:28", "128.80", 1), ("11:29", "11:29", "135.00", 1),
                           ("11:30", "11:30", "135.10", 1), ("11:31", "15:58", "135.20", 1),
                           ("15:59", "15:59", "136.00", 1)),
         [(-1, "11:01", "128.80", "11:31", "135.20", "signal"),
          (1, "11:31", "135.20", "15:59", "136.00", "scheduled")], "129.00", "135.00")):
    f.case(nm, "The day of B-6 after a calm history: daily moves of about half a percent, sd = "
           "%.8f, 0.02/sd = %.5f, which lies between the short cap 3.33 and the long cap 4.00."
           % (sdc, lev), {T: day(("09:30", "10:58", "132.00", 1000), *segs)}, closes=CALM)
    s1 = rows[0][0]
    act = {1: ("open_long", "reverse_to_short"), -1: ("open_short", "reverse_to_long")}[s1]
    a = {"11:00": (0, act[0]), "11:30": (s1, act[1])}
    ds = {"11:00": dict(OK0, p=F(d1)), "11:30": dict(OK0, p=F(d2))}
    for x in ds.values():
        del x["vwap"]

    def go16(specs, run, sizes, why):
        tr = [te(r, sizes[r[0]]) for r in rows]
        kw = {"vol_window_status": "complete", "sigma_d": sdc} if specs == X2 else {}
        f.run(specs, run, why, tr, {T: ses(tr, SX, **kw)}, {T: acted(ds, a)},
              orders=[order("open", s1, sizes[s1], "11:00", (rows[0][1], rows[0][2])),
                      order("close", s1, sizes[s1], "11:30", (rows[0][3], rows[0][4])),
                      order("open", -s1, sizes[-s1], "11:30", (rows[1][1], rows[1][2]))])
    go16(X2, r_exec(margin="M-maint-ref"), {1: nl, -1: ns},
         "Long: min(4.00, %.5f) = %.5f, 2825 = floor(100000 x %.5f / 132 = 2825.58). Short: "
         "min(3.33, %.5f) = 3.33, 2522 = floor(333000/132 = 2522.73). The count changes on the "
         "reversal." % (lev, lev, lev, lev))
    go16(X2, r_exec(margin={"scenario": "fixture", "long": "2.00", "short": "1.50"}),
         {1: is_floor(1515, 100000, 2, "132.00"), -1: is_floor(1136, 100000, F("1.50"), "132.00")},
         "cap_d set directly: long 2.00, 1515 = floor(200000/132); short 1.50, 1136 = "
         "floor(150000/132).")
    go16(X2, r_exec(), {1: 757, -1: 757}, "M-1x: both caps are 1.00, so both counts are 757.")
    go16(X1, r_exec(margin="M-maint-ref"), {1: 757, -1: 757},
         "B1-exec has no leverage cap (IC-31): floor(100000/132) = 757 on both sides, also under "
         "M-maint-ref.")
f.na(PAPER + CODE, "One cap for both sides (4x), or none; cap_d by side belongs to the -exec files "
     "(SPEC 3, 4.6).")

# ================================================================ B-17

f = fixture("B-17", "Change every field of bar tau")
for nm, b11, b1130, o11, o1130 in (
        ("base", ["135.10", "135.30", "134.90", "135.15", 5],
         ["128.90", "129.10", "128.70", "128.85", 5], "135.10", "128.90"),
        ("bars 11:00 and 11:30 changed", ["140.00", "141.00", "120.00", "121.00", 999],
         ["125.00", "139.00", "124.00", "138.00", 777], "140.00", "125.00")):
    f.case(nm, "Long at 11:00, reversed at 11:30. The two cases differ only in bars 11:00 and 11:30, "
           "the bars that start at a decision time, in all five fields.",
           {T: day(("09:30", "10:58", "132.00", 1000), ("10:59", "10:59", "135.00", 1),
                   ("11:01", "11:28", "135.20", 1), ("11:29", "11:29", "129.00", 1),
                   ("11:31", "15:58", "128.80", 1), ("15:59", "15:59", "128.00", 1),
                   bars={"11:00": b11, "11:30": b1130})})
    ds = {"11:00": dc("135.00", S64, "132.00", "132.00", v11),
          "11:30": dict(OK0, p=F(129), vwap=vw(
              ("132.00", 1000, 89), ("135.00", 1, 1), (tp3(*b11[1:4]), b11[4], 1),
              ("135.20", 1, 28), ("129.00", 1, 1)))}
    a = {"11:00": (0, "open_long"), "11:30": (1, "reverse_to_short")}
    tr = [te(r, 757) for r in ex6]
    f.run(EXEC, r_exec(), "E1: decision, size, orders and fills are the same in both cases (135.20 "
          "and 128.80, the opens of bars 11:01 and 11:31). VWAP at 11:30 contains bar 11:00, which "
          "had ended by then; the decision is the same.", tr, {T: ses(tr, SX)}, {T: acted(ds, a)},
          orders=[order("open", 1, 757, "11:00", ("11:01", "135.20")),
                  order("close", 1, 757, "11:30", ("11:31", "128.80")),
                  order("open", -1, 757, "11:30", ("11:31", "128.80"))])
    tr = [te((1, "11:00", o11, "11:30", o1130, "signal"), 757, lvl="E0"),
          te((-1, "11:30", o1130, "15:59", "128.00", "scheduled"), 757, lvl="E0")]
    f.run(EXEC, r_exec(lvl="E0"), "E0: the fill is the open of bar tau, so it follows the change: %s "
          "and %s." % (o11, o1130), tr, {T: ses(tr, SX)}, {T: acted(ds, a)},
          orders=[order("open", 1, 757, "11:00", ("11:00", o11), lvl="E0"),
                  order("close", 1, 757, "11:30", ("11:30", o1130), lvl="E0"),
                  order("open", -1, 757, "11:30", ("11:30", o1130), lvl="E0")])
f.na(PAPER + CODE, "The row compares E0 with E1, which only the -exec files have.")

# ================================================================ B-18

f = fixture("B-18", "Bar tau + 1 min missing when the order opens a position")
OPN = {"10:30": dc("135.00", S64, "132.00", "132.00", VLH["10:30"])}
DQ, XU = "data_quality_unresolved", "execution_unobservable"
HD = [("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
      ("10:30", "10:30", "135.10", 1)]
AFT = [("10:45", "10:45", "134.50", 1), ("10:46", "10:58", "134.40", 1),
       ("10:59", "10:59", "133.00", 1), ("11:00", "11:00", "132.90", 1),
       ("11:01", "15:59", "132.80", 1)]
f.case("halt known at the decision", "Halt from 10:29:30 to 10:45:00. Its notice (10:29:31) is there "
       "at decision_ts 10:30:01. Bars 10:30 to 10:44 are missing, G-halt. From 11:00 on the price is "
       "inside the band.", {T: day(*(HD + AFT), omit=["10:30-10:44"])},
       gaps=[[T, "10:30-10:44", "G-halt"]],
       halts=[{"date": T, "start": "10:29:30", "end": "10:45:00"}])
v1100 = vw(("132.00", 1000, 59), ("135.00", 1, 1), ("134.50", 1, 1), ("134.40", 1, 13),
           ("133.00", 1, 1))
f.run(EXEC, r_exec(), "The rule decides to open (135.00 > 134.0625). A halt that is known and in "
      "force stops the opening order: no order, zero return, no_order_halt. The file is flat and its "
      "later decisions are taken as usual (IC-25); 133.00 at 11:00 is inside.", [],
      {T: ses([], ["no_order_halt"])},
      {T: acted(dict(OPN, **{"11:00": dc("133.00", S64, "132.00", "132.00", v1100)}),
                {"10:30": (0, "open_long", ["no_order_halt"]), "11:00": (0, "none")})}, orders=[])
for nm, start, txt in (
        ("halt begins after the decision", "10:30:30",
         "Halt from 10:30:30, after decision_ts 10:30:01."),
        ("halt notice arrives after the decision", "10:30:01",
         "Halt from 10:30:01. It is in force at decision_ts 10:30:01, but its notice arrives at "
         "10:30:02 (feed delay 1 s).")):
    f.case(nm, txt + " Trading resumes at 10:45:00. Bars 10:31 to 10:44 are missing, G-halt; bar "
           "10:30 exists.", {T: day(*(HD + AFT), omit=["10:31-10:44"])},
           gaps=[[T, "10:31-10:44", "G-halt"]],
           halts=[{"date": T, "start": start, "end": "10:45:00"}])
    f.run(EXEC, r_exec(), "The order is sent; no eligible print exists in its lifetime, and bars do "
          "not show whether it executed. No return is recorded and modelling stops.", [],
          {T: ses([], [XU], status="unpriced", ctx=["fill_reference"])},
          {T: acted(OPN, {"10:30": (0, "open_long", [XU])})},
          orders=[order("open", 1, 757, "10:30", outcome="unobservable", gap="G-halt")])
    tr = [te((1, "10:45", "134.50", "11:01", "132.80", "signal"), 757)]
    f.run(EXEC, r_exec(lifetime_rule="SG-reopen"), "SG-reopen: the order works until the end of the "
          "first bar after the resumption. That is bar 10:45, open 134.50, so the extended expiry is "
          "10:46:00. At 11:00 the price 133.00 is below the long stop (UB = 134.0625) and gives no "
          "signal under .code: closed at the open of bar 11:01.", tr, {T: ses(tr)},
          {T: acted({"10:30": OPN["10:30"],
                     "11:00": {k: x for k, x in dict(OK0, p=F(133)).items() if k != "vwap"}},
                    {"10:30": (0, "open_long"), "11:00": (1, "close")})},
          orders=[order("open", 1, 757, "10:30", ("10:45", "134.50"), gap="G-halt",
                        life="SG-reopen", expiry="10:46:00"),
                  order("close", 1, 757, "11:00", ("11:01", "132.80"))])
f.case("verified no-trade minute", "Bar 10:31 is missing, class G-notrade. Bar 10:32 opens at "
       "135.30. From 11:00 on the price is inside the band.",
       {T: day(*(HD + [("10:32", "10:32", "135.30", 1), ("10:33", "10:58", "135.20", 1)] + AFT[2:]))},
       gaps=[[T, "10:31", "G-notrade"]])
f.run(EXEC, r_exec(), "Order of record: cancelled at 10:32:00, no modelled fill, zero return, "
      "counted.", [], {T: ses([], ["entry_expired_no_print"])},
      {T: acted(OPN, {"10:30": (0, "open_long", ["entry_expired_no_print"])})},
      orders=[order("open", 1, 757, "10:30", outcome="expired", gap="G-notrade")])
tr = [te((1, "10:32", "135.30", "11:01", "132.80", "signal"), 757)]
oo = [order("open", 1, 757, "10:30", ("10:32", "135.30"), gap="G-notrade", life="SG-nextbar",
            expiry="10:33:00"), order("close", 1, 757, "11:00", ("11:01", "132.80"))]
f.run(EXEC, r_exec(lifetime_rule="SG-nextbar"), "SG-nextbar: the order works until the end of the "
      "next bar that exists, 10:32, so the extended expiry is 10:33:00 and the price is its open, "
      "135.30.", tr, {T: ses(tr)}, {T: acted(OPN, {"10:30": (0, "open_long")})}, orders=oo)
f.run(EXEC, r_exec(notrade_record="nextbar_fill"), "H-12 set to nextbar_fill: the SG-nextbar fill is "
      "the result of record, and the order row carries that lifetime.", tr, {T: ses(tr)}, orders=oo)
f.run(EXEC, r_exec(notrade_record="unpriced"), "H-12 set to unpriced: no return is recorded; the "
      "flag stays entry_expired_no_print (IC-24).", [],
      {T: ses([], ["entry_expired_no_print"], status="unpriced", ctx=["fill_reference"])})
for cls in ("G-data", None):
    f.case("data gap" if cls else "no class supplied", "Bar 10:31 is missing, %s."
           % ("class G-data" if cls else "and the gap table does not list it"),
           {T: day(*(HD + [("10:32", "10:32", "135.30", 1), ("10:33", "10:58", "135.20", 1)]
                     + AFT[2:]))}, gaps=[[T, "10:31", "G-data"]] if cls else None)
    for ov in ({}, {"lifetime_rule": "SG-nextbar"}):
        f.run(EXEC, r_exec(**ov), "The order is sent. The gap says nothing about the market: no return "
              "is recorded, and the open of bar 10:32 is not used"
              + (", under SG-nextbar either." if ov else "."), [],
              {T: ses([], [DQ], status="unpriced", ctx=["fill_reference"])},
              None if ov else {T: acted(OPN, {"10:30": (0, "open_long")})},
              orders=None if ov else [order("open", 1, 757, "10:30", gap=cls or "none",
                                            outcome="data_quality_unresolved")])
f.na(PAPER + CODE, "The file does not price an order at bar tau + 1 min. A paper file whose decision "
     "bar is missing is fixture B-64.")
f.q("Under SG-nextbar with a G-data or unclassed fill reference, and under either sensitivity with the "
    "other gap class, it is not said which lifetime_rule and entry_expiry_ts the order row shows: those of "
    "the sensitivity, or F-AX3. The orders of those runs are left out.")
f.q("No passage names a session or decision flag for an opening order that a sensitivity fills "
    "(SG-reopen, SG-nextbar, nextbar_fill). IC-21 says 'the flag follows the class of the "
    "fill-reference minute', which can be read as applying to such fills too; SPEC 2.5 names flags "
    "only for closing orders and for opening orders without a fill, and IC-23 gives the flag of record "
    "only when the sensitivity finds no bar. Written: no flag for a filled order.")

# ================================================================ B-19

f = fixture("B-19", "Bar tau + 1 min missing when the order closes a position, and on a reversal")
H19 = [("09:30", "10:28", "132.00", 1000), ("10:29", "10:29", "135.00", 1),
       ("10:30", "10:30", "135.10", 1), ("10:31", "11:28", "135.20", 1)]
G19 = [("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 58)]
O1 = order("open", 1, 757, "10:30", ("10:31", "135.20"))
EH, ED = "exit_after_halt", "exit_ref_delayed"


def close19(cls, xbar=None, xref=None):
    if xbar is None:
        return order("close", 1, 757, "11:30", outcome="data_quality_unresolved", gap=cls)
    return order("close", 1, 757, "11:30", (xbar, xref), gap=cls, fc=CBS)


HK = [{"date": T, "start": "11:29:30", "end": "11:45:00"}]
HU = [{"date": T, "start": "11:30:30", "end": "11:45:00"}]
CLOSE_D = {"11:30": dc("133.00", S64, "132.00", "132.00", vw(*(G19 + [("133.00", 1, 1)])))}
AFT19 = [("11:29", "11:29", "133.00", 1), ("11:30", "11:30", "132.90", 1),
         ("11:32", "11:32", "132.60", 1), ("11:33", "15:59", "132.40", 1)]
for nm, halts, om in (("closing order, halt known at the decision", HK, "11:30-11:44"),
                      ("closing order, halt not known at the decision", HU, "11:31-11:44")):
    f.case(nm, "Long from 10:30. At 11:30 the price is 133.00: inside the band, below the long stop. "
           "Halt from %s to 11:45:00; bars %s missing, G-halt. Bar 11:45 opens at 132.50."
           % (halts[0]["start"], om),
           {T: day(*(H19 + AFT19 + [("11:45", "11:45", "132.50", 1)]), omit=[om])},
           gaps=[[T, om, "G-halt"]], halts=halts)
    tr = [te((1, "10:31", "135.20", "11:45", "132.50", "signal"), 757, flags=[EH], xc=CBS)]
    f.run(EXEC, r_exec(), "Closing orders are always sent and never expire. The exit is the open of "
          "the first bar after the recorded resumption, 11:45, with exit_after_halt.", tr,
          {T: ses(tr, [EH])}, {T: acted(CLOSE_D, {"11:30": (1, "close")})},
          orders=[O1, close19("G-halt", "11:45", "132.50")])
f.case("closing order, verified no-trade minute", "As above; only bar 11:31 is missing, G-notrade. "
       "Bar 11:32 opens at 132.60.", {T: day(*(H19 + AFT19))}, gaps=[[T, "11:31", "G-notrade"]])
tr = [te((1, "10:31", "135.20", "11:32", "132.60", "signal"), 757, flags=[ED], xc=CBS)]
f.run(EXEC, r_exec(), "The exit is the open of the next bar that exists, 11:32, with "
      "exit_ref_delayed.", tr, {T: ses(tr, [ED])}, {T: acted(CLOSE_D, {"11:30": (1, "close")})},
      orders=[O1, close19("G-notrade", "11:32", "132.60")])
for cls in ("G-data", None):
    f.case("closing order, " + ("data gap" if cls else "no class supplied"),
           "As above; bar 11:31 is missing, %s." % ("G-data" if cls else "not listed in the table"),
           {T: day(*(H19 + AFT19))}, gaps=[[T, "11:31", cls]] if cls else None)
    f.run(EXEC, r_exec(), "No exit price is assumed; the open of bar 11:32 is not used. No return is "
          "recorded. The trade keeps its entry.", [held(1, 757, "10:31", "135.20")],
          {T: ses([], [DQ], status="unpriced", ctx=["fill_reference"])},
          {T: acted(CLOSE_D, {"11:30": (1, "close")})}, orders=[O1, close19(cls or "none")])
REV_D = {"11:30": dc("129.00", S64, "132.00", "132.00", vw(*(G19 + [("129.00", 1, 1)])))}
R19 = [("11:29", "11:29", "129.00", 1), ("11:30", "11:30", "128.90", 1),
       ("11:32", "11:32", "128.70", 1), ("11:33", "15:59", "131.00", 1)]
f.case("reversal, halt known at the decision", "Long from 10:30. At 11:30 the price is 129.00, below "
       "the lower band: close and open short. Halt from 11:29:30 to 11:45:00; bars 11:30 to 11:44 "
       "missing. Bar 11:45 opens at 130.50; later prices are inside the band.",
       {T: day(*(H19 + R19 + [("11:45", "11:45", "130.50", 1)]), omit=["11:30-11:44"])},
       gaps=[[T, "11:30-11:44", "G-halt"]], halts=HK)
tr = [te((1, "10:31", "135.20", "11:45", "130.50", "signal"), 757, flags=[EH], xc=CBS)]
f.run(EXEC, r_exec(), "Closing leg, closing-order table: sent, priced at the open of bar 11:45. "
      "Opening leg, opening-order table: not sent while a known halt is in force. The session is "
      "priced with the result of the long.", tr, {T: ses(tr, [EH, "no_order_halt"])},
      {T: acted(REV_D, {"11:30": (1, "reverse_to_short", ["no_order_halt"])})},
      orders=[O1, close19("G-halt", "11:45", "130.50")])
f.case("reversal, halt not known at the decision", "As above; the halt starts at 11:30:30 and bar "
       "11:30 exists.",
       {T: day(*(H19 + R19 + [("11:45", "11:45", "130.50", 1)]), omit=["11:31-11:44"])},
       gaps=[[T, "11:31-11:44", "G-halt"]], halts=HU)
tr = [te((1, "10:31", "135.20", "11:45", "130.50", "signal"), 757, flags=[EH], xc=CBS, priced=False)]
f.run(EXEC, r_exec(), "Closing leg: the open of bar 11:45. Opening leg: sent, no print in its "
      "lifetime, execution_unobservable. The position after 11:30 is unknown, so the session has no "
      "recorded return; the long keeps its result per share and no dollar result.", tr,
      {T: ses([], [EH, XU], status="unpriced", ctx=["fill_reference"])},
      {T: acted(REV_D, {"11:30": (1, "reverse_to_short", [XU])})},
      orders=[O1, close19("G-halt", "11:45", "130.50"),
              order("open", -1, 757, "11:30", outcome="unobservable", gap="G-halt")])
f.case("reversal, verified no-trade minute", "As above; no halt; only bar 11:31 is missing, "
       "G-notrade. Bar 11:32 opens at 128.70.", {T: day(*(H19 + R19))},
       gaps=[[T, "11:31", "G-notrade"]])
tr = [te((1, "10:31", "135.20", "11:32", "128.70", "signal"), 757, flags=[ED], xc=CBS)]
f.run(EXEC, r_exec(), "Closing leg: the open of the next bar that exists, 11:32. Opening leg: "
      "cancelled at 11:32:00, no fill; it does not take the 11:32 open that the closing leg takes. "
      "Priced, flat afterwards.", tr, {T: ses(tr, [ED, "entry_expired_no_print"])},
      {T: acted(REV_D, {"11:30": (1, "reverse_to_short", ["entry_expired_no_print"])})},
      orders=[O1, close19("G-notrade", "11:32", "128.70"),
              order("open", -1, 757, "11:30", outcome="expired", gap="G-notrade")])
f.case("reversal, data gap", "As above; bar 11:31 is missing, G-data.", {T: day(*(H19 + R19))},
       gaps=[[T, "11:31", "G-data"]])
f.run(EXEC, r_exec(), "Neither leg has a price. No return is recorded; the long keeps its entry only "
      "and no short is listed.", [held(1, 757, "10:31", "135.20")],
      {T: ses([], [DQ], status="unpriced", ctx=["fill_reference"])},
      {T: acted(REV_D, {"11:30": (1, "reverse_to_short")})})
f.na(PAPER + CODE, "The file does not price an order at bar tau + 1 min. A paper file whose decision "
     "bar is missing is fixture B-64.")
f.q("Reversal in a halt that was not known at the decision. SPEC 2.5 and VAL B-19 send each leg to its "
    "own table, so the closing leg is priced at the first bar after the resumption (11:45). IC-37 says "
    "modelling stops at the first thing that is unknown; by the clock the opening leg is unknown at "
    "11:32, before 11:45, and the closing leg would then have no exit. Written for the first reading.")
f.q("Reversal with a G-data fill reference: IC-37 stops the modelling at the closing leg, and "
    "INTERFACE 3.4 lists every order that was sent, both legs being sent at one moment. Whether the "
    "opening leg has an order row is not said. The orders of that run are left out.")

# ================================================================ B-20

f = fixture("B-20", "Declared delays at E1")
f.case("one signal at 10:30", "Long at 10:30, held to the close.", {T: day(*LH)})
for nm, dl in (("a total of exactly 60 s (20 + 20 + 10 + 10)", ("20", "20", "10", "10")),
               ("a total of zero", ("0", "0", "0", "0")),
               ("a wait of 61 s that alone takes the total past 60 s", ("1", "61", "1", "1"))):
    f.run(EXEC, r_exec(dl=dict(zip(("feed", "wait", "proc", "tx"), dl))),
          "The condition is 0 < delta < 60 s, counted from tau. Here: %s. Refused." % nm,
          refusal="delay_condition")
tr = [te(LHx, 757)]
f.run(EXEC, r_exec(dl={"feed": "1", "wait": "10", "proc": "2", "tx": "3"}),
      "1 + 10 + 2 + 3 = 16 s: accepted. The order is live at 10:30:16, strictly before 10:31:00, and "
      "the proxy price is the open of bar 10:31 as with any valid declaration.", tr,
      {T: ses(tr, SX)}, orders=[order("open", 1, 757, "10:30", ("10:31", "135.20"),
                                      dl=(1, 10, 2, 3))])
f.na(PAPER + CODE, "The file has no entry level and declares no delays.")

# ================================================================ B-21

f = fixture("B-21", "As A-34 to A-37, for Strategy B opening orders and cells")
LATE = [("09:30", "15:28", "132.00", 1000), ("15:29", "15:29", "135.00", 1),
        ("15:30", "15:30", "135.10", 1)]
OPL = {"15:30": dc("135.00", S64, "132.00", "132.00", vw(("132.00", 1000, 359), ("135.00", 1, 1)))}
f.case("trading does not resume (A-34)", "The entry is decided at 15:30, the last decision. A halt "
       "starts at 15:30:30 and trading does not resume in the session. Bars 15:31 to 15:59 are "
       "missing, G-halt.", {T: day(*LATE)}, gaps=[[T, "15:31-15:59", "G-halt"]],
       halts=[{"date": T, "start": "15:30:30", "end": None}])
un = {T: ses([], [XU], status="unpriced", ctx=["fill_reference"])}
f.run(EXEC, r_exec(), "Output of record: sent, no print in its lifetime, no recorded return; "
      "lifetime F-AX3, expiry 15:32:00.", [], un,
      {T: acted(OPL, {"15:30": (0, "open_long", [XU])})},
      orders=[order("open", 1, 757, "15:30", outcome="unobservable", gap="G-halt")])
f.run(EXEC, r_exec(lifetime_rule="SG-reopen"), "No bar follows the halt, so the sensitivity has no "
      "fill either; the outcome stays that of record and the extended expiry is the session's close "
      "(IC-23).", [], un, orders=[order("open", 1, 757, "15:30", outcome="unobservable",
                                        gap="G-halt", life="SG-reopen", expiry="16:00:00")])
f.case("no later bar (A-34)", "The same entry. Bars 15:31 to 15:59 are missing, every one G-notrade.",
       {T: day(*LATE)}, gaps=[[T, "15:31-15:59", "G-notrade"]])
ze = {T: ses([], ["entry_expired_no_print"])}
f.run(EXEC, r_exec(), "Output of record: cancelled at 15:32:00, zero return; lifetime F-AX3.", [], ze,
      {T: acted(OPL, {"15:30": (0, "open_long", ["entry_expired_no_print"])})},
      orders=[order("open", 1, 757, "15:30", outcome="expired", gap="G-notrade")])
f.run(EXEC, r_exec(lifetime_rule="SG-nextbar"), "No later bar exists, so no fill under the "
      "sensitivity; zero return, and the extended expiry is the session's close (IC-23).", [], ze,
      orders=[order("open", 1, 757, "15:30", outcome="expired", gap="G-notrade",
                    life="SG-nextbar", expiry="16:00:00")])
MISS = day(*(LH[:3] + [("10:32", "15:58", "135.40", 1), LH[4]]))
f.case("data gap that the second source covers (A-35)", "Bar 10:31 is missing in the primary source, "
       "G-data. The second source is unadjusted, has a convention proof and holds the bar: open "
       "135.20.", {T: MISS}, gaps=[[T, "10:31", "G-data"]],
       second={"adjusted": False, "convention_proof": True,
               "days": {T: {"bars": {"10:31": ["135.20", "135.50", "135.10", "135.30", 1]}}}})
tr = [te(LHx, 757)]
RS = "recovered_second_source"
f.run(EXEC, r_exec(), "Recovered before the run and priced by the ordinary rules at 135.20.", tr,
      {T: ses(tr, SX + [RS])}, orders=[order("open", 1, 757, "10:30", ("10:31", "135.20"))],
      cell={"class": "complete_recovered", "n_sessions": 1, "n_priced": 1, "n_unpriced": 0,
            "recovered": [T], "unpriced_own": [], "unpriced_equity_only": []})
f.case("data gap that the second source does not cover (A-35)", "The same gap. The second source "
       "holds only bar 10:33 of that day.", {T: MISS}, gaps=[[T, "10:31", "G-data"]],
       second={"adjusted": False, "convention_proof": True,
               "days": {T: {"bars": {"10:33": bar("135.40")}}}})
f.run(EXEC, r_exec(), "Not recovered: no return recorded, never zero, and the open of bar 10:32 "
      "(135.40) is not used.", [], {T: ses([], [DQ], status="unpriced", ctx=["fill_reference"])},
      orders=[order("open", 1, 757, "10:30", outcome="data_quality_unresolved", gap="G-data")],
      cell={"class": "incomplete", "n_sessions": 1, "n_priced": 0, "n_unpriced": 1,
            "unpriced_own": [T], "headline": None, "recovered": []})


def figures(rets):
    """The five figures of VAL 8.1 for a stated series that never falls."""
    n = len(rets)
    prod = F(1)
    for x in rets:
        assert x >= 0
        prod *= 1 + x
    m = sum(rets) / n
    var = sum((x - m) ** 2 for x in rets) / (n - 1)
    s = dec_(var).sqrt()
    return {"total_return": prod - 1, "mean_ret": m, "ann_vol": s * Decimal(252).sqrt(),
            "sharpe": dec_(m) / s * Decimal(252).sqrt(), "max_drawdown": 0}


D17 = day(*LH)
D18 = day(("09:30", "10:28", "136.00", 1000), ("10:29", "10:29", "139.50", 1),
          ("10:30", "10:30", "139.60", 1), ("10:31", "15:58", "139.70", 1),
          ("15:59", "15:59", "141.50", 1))
D19s = [("09:30", "10:28", "141.00", 1000), ("10:29", "10:29", "145.00", 1),
        ("10:30", "10:30", "145.10", 1), ("10:32", "15:58", "145.40", 1),
        ("15:59", "15:59", "146.50", 1)]
D20 = day(("09:30", "10:28", "146.00", 1000), ("10:29", "10:29", "150.50", 1),
          ("10:30", "10:30", "150.60", 1), ("10:31", "15:58", "150.70", 1),
          ("15:59", "15:59", "151.50", 1))
D21 = day(("09:30", "15:59", "150.00", 1000))
SER = {D[17]: D17, D[18]: D18, D[19]: day(*D19s), D[20]: D20, D[21]: D21}
for k_ in range(17, 22):     # 0.02/sd stays above 1 in every session, so cap_d = 1.00 sets B2
    cc = CALM + ["136.00", "141.50", "146.50", "151.50"]
    assert v02 / stdev(cc[k_ - 16:k_ - 1], 13) > 1
x17 = te(LHx, is_floor(757, 100000, 1, "132.00"), D[17])
A18 = 100000 + x17["net"]
x18 = te((1, "10:31", "139.70", "15:59", "141.50", "scheduled"), is_floor(739, A18, 1, "136.00"),
         D[18])
A19 = A18 + x18["net"]
f.case("series with an unpriced session (A-36)", "Five sessions, %s to %s. The first two and the "
       "fourth break out and gain. In the third, bar 10:31 is missing (G-data) after an entry was "
       "decided. The fifth has no signal. The history is calm, so B2-exec sizes at cap_d = 1.00 in "
       "every session." % (D[17], D[21]), SER, cal=21, closes=CALM,
       gaps=[[D[19], "10:31", "G-data"]])
r17, r18 = x17["net"] / 100000, x18["net"] / A18
x20 = te((1, "10:31", "150.70", "15:59", "151.50", "scheduled"), None, D[20])
n19 = is_floor(722, A19, 1, "141.00")
f.run(EXEC, r_exec(D[17]), "Session 3 has no recorded return. Session 4 is read with unknown equity: "
      "its trade is formed per share, without a share count, and it has no return. Session 5 opens "
      "nothing: zero, priced, equity still unknown. The cell is incomplete whatever the two scenarios "
      "show. Descriptive figures cover sessions 1 and 2 only (IC-39). Scenarios: series r1, r2, x, x, "
      "0 with x = the lowest, then the highest, of r1 and r2. r1 = %.10f, r2 = %.10f." % (r17, r18),
      [x17, x18, x20],
      {D[17]: ses([x17], SX), D[18]: ses([x18], SX, A=A18),
       D[19]: ses([], [DQ], A=A19, status="unpriced", ctx=["fill_reference"]),
       D[20]: ses([], ["equity_unknown"] + SX, A=None, eq="unknown", status="unpriced"),
       D[21]: ses([], A=None, eq="unknown")},
      orders=[order("open", 1, 757, "10:30", ("10:31", "135.20"), date=D[17]),
              order("open", 1, 739, "10:30", ("10:31", "139.70"), date=D[18]),
              order("open", 1, n19, "10:30", outcome="data_quality_unresolved", gap="G-data",
                    date=D[19]),
              order("open", 1, None, "10:30", ("10:31", "150.70"), date=D[20])],
      cell={"class": "incomplete", "n_sessions": 5, "n_priced": 3, "n_unpriced": 2, "n_warmup": 0,
            "unpriced_own": [D[19]], "unpriced_equity_only": [D[20]],
            "equity_unknown_from": D[20], "recovered": [], "headline": None,
            "descriptive": dict(figures([r17, r18]), n=2, of=5),
            "or_low": figures([r17, r18, min(r17, r18), min(r17, r18), F(0)]),
            "or_high": figures([r17, r18, max(r17, r18), max(r17, r18), F(0)])})
f.case("the same series, recovered (A-37)", "The same series. The second source, unadjusted and with "
       "a convention proof, holds the missing bar: open 145.20.", SER, cal=21, closes=CALM,
       gaps=[[D[19], "10:31", "G-data"]],
       second={"adjusted": False, "convention_proof": True,
               "days": {D[19]: {"bars": {"10:31": ["145.20", "145.60", "145.00", "145.30", 1]}}}})
x19 = te((1, "10:31", "145.20", "15:59", "146.50", "scheduled"), n19, D[19])
A20 = A19 + x19["net"]
x20 = te((1, "10:31", "150.70", "15:59", "151.50", "scheduled"), is_floor(704, A20, 1, "146.00"),
         D[20])
A21 = A20 + x20["net"]
f.run(EXEC, r_exec(D[17]), "Every session is priced; the cell is complete_recovered and has headline "
      "figures.", [x17, x18, x19, x20],
      {D[17]: ses([x17], SX), D[18]: ses([x18], SX, A=A18), D[19]: ses([x19], SX + [RS], A=A19),
       D[20]: ses([x20], SX, A=A20), D[21]: ses([], A=A21)},
      cell={"class": "complete_recovered", "n_sessions": 5, "n_priced": 5, "n_unpriced": 0,
            "n_warmup": 0, "unpriced_own": [], "unpriced_equity_only": [],
            "equity_unknown_from": None, "recovered": [D[19]],
            "headline": figures([r17, r18, x19["net"] / A19, x20["net"] / A20, F(0)]),
            "descriptive": None, "or_low": None, "or_high": None})
f.na(PAPER, "The file prices no order at bar tau + 1 min. Its own gaps are fixture B-64; an incomplete "
     "and a complete cell of a paper file are in B-25.")
f.na(CODE, "No order lifetimes; the cell of a code file is withheld (F-B12).")
f.q("The sign of max_drawdown is not stated (IC-39 and INTERFACE 3.5 say what it is measured on, not "
    "whether a fall of 5% is reported as 0.05 or -0.05). The series here never falls, so the figure is "
    "0 under both.")

# ================================================================ B-22

f = fixture("B-22", "The decision bar is missing, by class")
G22 = [("09:30", "10:27", "132.00", 1000), ("10:28", "10:28", "135.00", 1),
       ("10:30", "10:30", "135.10", 1), ("10:31", "11:27", "135.20", 1),
       ("11:28", "11:28", "133.00", 1), ("11:30", "11:30", "132.90", 1),
       ("11:31", "15:59", "132.80", 1)]
CAR = "decision_price_carried"
g = [("132.00", 1000, 58), ("135.00", 1, 1)]
ds = {"10:30": dc("135.00", S64, "132.00", "132.00", vw(*g)),
      "11:30": dc("133.00", S64, "132.00", "132.00",
                  vw(*(g + [("135.10", 1, 1), ("135.20", 1, 57), ("133.00", 1, 1)])))}
tr = [te((1, "10:31", "135.20", "11:31", "132.80", "signal"), 757)]
for cls in ("G-halt", "G-notrade"):
    f.case(cls, "Bars 10:29 and 11:29, the decision bars of 10:30 and 11:30, are missing, %s. The "
           "latest existing bars are 10:28 (135.00) and 11:28 (133.00).%s"
           % (cls, " Each halt ends at the decision time." if cls == "G-halt" else ""),
           {T: day(*G22)}, gaps=[[T, "10:29", cls], [T, "11:29", cls]],
           halts=[{"date": T, "start": "10:29:00", "end": "10:30:00"},
                  {"date": T, "start": "11:29:00", "end": "11:30:00"}] if cls == "G-halt" else None)
    f.run(EXEC, r_exec(), "The decision price is the close of the latest existing bar. 10:30: 135.00 "
          "above UB = 134.0625: long. 11:30: 133.00, below the long stop and without a signal under "
          ".code: closed. VWAP is exact without the missing minutes. "
          + ("At 10:30:01 trading has resumed, so the opening order is sent." if cls == "G-halt"
             else ""), tr, {T: ses(tr, [CAR])},
          {T: acted(ds, {"10:30": (0, "open_long", [CAR]), "11:30": (1, "close", [CAR])})},
          orders=[order("open", 1, 757, "10:30", ("10:31", "135.20")),
                  order("close", 1, 757, "11:30", ("11:31", "132.80"))])
for cls in ("G-data", None):
    f.case(cls or "no class supplied", "Bar 10:29 exists (135.00). Bar 11:29 is missing, %s, with a "
           "long open." % (cls or "not listed in the table"),
           {T: day(*(G22 + [("10:29", "10:29", "135.00", 1)]))},
           gaps=[[T, "11:29", cls]] if cls else None)
    f.run(EXEC, r_exec(), "The 11:30 decision cannot be evaluated, so the state of the position is "
          "unknown from there. No return is recorded; the close of bar 11:28 is not used.",
          [held(1, 757, "10:31", "135.20")],
          {T: {k: x for k, x in ses([], [DQ], status="unpriced").items()
               if k != "unpriced_context"}},
          {T: {"11:30": dict(UNRES, position_before=1)}},
          orders=[order("open", 1, 757, "10:30", ("10:31", "135.20"))],
          cell={"class": "incomplete", "unpriced_own": [T]})
f.na(PAPER, "B-22 is an -exec fixture; the paper files are fixture B-64 (VAL B-64).")
f.na(CODE, "SPEC 2.6 does not apply to code files: the row does not exist and no decision is taken "
     "(SPEC 4.4, 4.10); fixture B-41.")
f.q("INTERFACE 3.3 gives null in p, sigma, UB, LB and vwap for a decision with action = unresolved. It does "
    "not say what flags and band_window_status hold there. Left out, here and in B-23.")
f.q("unpriced_context when the decision bar is missing with G-data. The bar that ends at tau is also a "
    "term of VWAP (SPEC 4.1, j <= m), and INTERFACE 3.1 lists every unknown input of the decision "
    "together, which gives [decision_bar, vwap_input]. SPEC 2.6 gives the decision bar one row and "
    "'any other bar ... which is an input to VWAP' another, which gives [decision_bar]. Left out of "
    "the expectation.")

# ================================================================ B-23

f = fixture("B-23", "A bar that is not a decision bar is missing before the last decision")
D23 = day(*LH, omit=["10:45"])
v23 = vw(("132.00", 1000, 59), ("135.00", 1, 1), ("135.10", 1, 1), ("135.20", 1, 28))
ds = {"10:30": dc("135.00", S64, "132.00", "132.00", VLH["10:30"]),
      "11:00": dc("135.20", S64, "132.00", "132.00", v23)}
for cls in ("G-halt", "G-notrade"):
    f.case(cls, "Bar 10:45 is missing, %s, with a long open." % cls, {T: D23},
           gaps=[[T, "10:45", cls]],
           halts=[{"date": T, "start": "10:45:00", "end": "10:46:00"}] if cls == "G-halt" else None)
    tr = [te(LHx, 757)]
    f.run(EXEC, r_exec(), "The minute had no volume: VWAP at 11:00 is formed from the other 89 bars. "
          "No other effect and no flag for it.", tr, {T: ses(tr, SX)},
          {T: acted(ds, {"10:30": (0, "open_long"), "11:00": (1, "none")})})
for cls in ("G-data", None):
    f.case(cls or "no class supplied", "Bar 10:45 is missing, %s, with a long open."
           % (cls or "not listed in the table"), {T: D23},
           gaps=[[T, "10:45", cls]] if cls else None)
    f.run(EXEC, r_exec(), "VWAP is unknown from 10:45 on, so the 11:00 decision cannot be evaluated: "
          "no return is recorded. Both -exec readings read VWAP.",
          [held(1, 757, "10:31", "135.20")],
          {T: ses([], [DQ], status="unpriced", ctx=["vwap_input"])},
          {T: {"11:00": dict(UNRES, position_before=1)}}, cell={"class": "incomplete"})
f.na(PAPER, "B-23 is an -exec fixture; the paper files are fixture B-64 (VAL B-64).")
f.na(CODE, "SPEC 2.6 does not apply to code files: the lag and the price difference run across the "
     "missing row (SPEC 4.4, 4.10).")

# ================================================================ B-24

f = fixture("B-24", "The last regular bar is missing; a data gap after the last decision's fill")
OPEN24 = held(1, 757, "10:31", "135.20")
f.case("halt in force at the close", "A halt starts at 15:50:00 and trading does not resume. Bars "
       "15:50 to 15:59 are missing, G-halt.", {T: day(*LH, omit=["15:50-15:59"])},
       gaps=[[T, "15:50-15:59", "G-halt"]], halts=[{"date": T, "start": "15:50:00", "end": None}])
f.run(EXEC, r_exec(), "The position cannot be closed in the session: no return, "
      "execution_unobservable.", [OPEN24],
      {T: ses([], [XU], status="unpriced", ctx=["scheduled_exit"])}, cell={"class": "incomplete"})
f.case("verified no-trade minutes at the close", "Bars 15:58 and 15:59 are missing, G-notrade. The "
       "latest existing bar is 15:57: open 135.60, close 135.80.",
       {T: day(*LH, bars={"15:57": ["135.60", "135.90", "135.50", "135.80", 1]},
               omit=["15:58-15:59"])}, gaps=[[T, "15:58-15:59", "G-notrade"]])
SC = "scheduled_exit_carried"
tr = [te((1, "10:31", "135.20", "15:57", "135.80", "scheduled"), 757, flags=[SC], xc=CBS)]
f.run(EXEC, r_exec(), "The exit is the close of the latest existing bar, the last traded price. It "
      "carries scheduled_exit_carried and not scheduled_exit_approx (IC-29).", tr,
      {T: ses(tr, [SC])}, cell={"class": "complete"})
for nm, gp, txt in (("data gap at the close", [[T, "15:59", "G-data"]],
                     "Bar 15:59 is missing, G-data."),
                    ("no class supplied at the close", None, "Bar 15:59 is missing, not listed."),
                    ("data gap before a verified last minute",
                     [[T, "15:58", "G-data"], [T, "15:59", "G-notrade"]],
                     "Bar 15:58 is missing, G-data, and bar 15:59, G-notrade.")):
    om = ["15:58-15:59"] if "15:58" in txt else ["15:59"]
    f.case(nm, txt, {T: day(*LH, omit=om)}, gaps=gp)
    f.run(EXEC, r_exec(), "No exit price is assumed: no return is recorded. "
          + ("One G-data minute after the latest existing bar is enough (IC-28)."
             if len(om[0]) > 5 else ""), [OPEN24],
          {T: ses([], [DQ], status="unpriced", ctx=["scheduled_exit"])}, cell={"class": "incomplete"})
f.case("data gap after the last decision's fill", "Bar 15:45 is missing, G-data. The last decision is "
       "15:30 and any fill of it 15:31; bar 15:59 exists.", {T: day(*LH, omit=["15:45"])},
       gaps=[[T, "15:45", "G-data"]])
tr = [te(LHx, 757)]
f.run(EXEC, r_exec(), "Nothing is tested between decisions, so the gap has no effect on the result. It "
      "is logged; no flag of the session shows it.", tr, {T: ses(tr, SX)}, cell={"class": "complete"})
f.na(PAPER, "B-24 is an -exec fixture; the paper files are fixture B-64 (VAL B-64).")
f.na(CODE, "SPEC 2.6 does not apply to code files: the last row present ends the day (SPEC 4.10).")

# ================================================================ B-25

f = fixture("B-25", "The 09:30 bar is missing, by class")
OV, OI = "no_trade_opening_verified", ["opening_input"]
D25 = day(*LH, omit=["09:30"])
for cls in ("G-halt", "G-notrade", "G-data", None):
    f.case(cls or "no class supplied", "Bar 09:30 of t is missing, %s. The rest of the day would give a "
           "long at 10:30." % (cls or "not listed in the table"), {T: D25},
           gaps=[[T, "09:30", cls]] if cls else None,
           halts=[{"date": T, "start": "09:30:00", "end": "09:31:00"}] if cls == "G-halt" else None)
    if cls in ("G-halt", "G-notrade"):
        w = "No trade printed in that minute: no order for anyone, zero return, priced, listed."
        s_, ce = ses([], [OV], Oday=None), {"class": "complete", "unpriced_own": []}
    else:
        w = "The market may have traded: no order is modelled and no return is recorded."
        s_ = ses([], [DQ], status="unpriced", ctx=OI, Oday=None)
        ce = {"class": "incomplete", "unpriced_own": [T], "headline": None}
    f.run(PAPER, r_paper(), w, [], {T: s_}, cell=ce)
    f.run(EXEC, r_exec(), w, [], {T: s_}, orders=[], cell=ce)
    if cls:
        w = "opening_gap_record = unpriced_any: no return is recorded whatever the class (IC-16)."
        s_ = ses([], [DQ], status="unpriced", ctx=OI, Oday=None)
        f.run(PAPER, r_paper(opening_gap_record="unpriced_any"), w, [], {T: s_})
        f.run(EXEC, r_exec(opening_gap_record="unpriced_any"), w, [], {T: s_}, orders=[])
f.case("data gap that the second source covers", "Bar 09:30 is missing, G-data. The second source, "
       "unadjusted and with a convention proof, holds it: open 132.00.", {T: D25},
       gaps=[[T, "09:30", "G-data"]],
       second={"adjusted": False, "convention_proof": True,
               "days": {T: {"bars": {"09:30": ["132.00", "132.30", "131.70", "132.00", 1000]}}}})
CR = {"class": "complete_recovered", "recovered": [T], "n_unpriced": 0}
w = "The recovered bar gives the day open, 132.00. Priced by the ordinary rules. "
for specs, n, t_ in ((["B0-paper", "B1-paper"], 757, "tP"), (["B2-paper"], 1462, "tP2")):
    tr = [tp(LHp, n)]
    f.run(specs, r_paper(), w + N_STD[t_] + ".", tr, {T: ses(tr, [RS], Oday=132)}, cell=CR)
tr = [te(LHx, 757)]
f.run(EXEC, r_exec(), w, tr, {T: ses(tr, SX + [RS], Oday=132)}, cell=CR)
p17 = tp(LHp, 757, D[17])
p18 = tp((1, "10:29", "139.50", "15:59", "141.50", "scheduled"),
         is_floor(740, 100000 + p17["net"], 1, "136.00"), D[18])
q17 = tp(LHp, is_floor(2825, 100000, F(lev), "132.00"), D[17])
sd18 = stdev(pick(CALM + ["136.00"], [3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]), 13)
q18 = tp((1, "10:29", "139.50", "15:59", "141.50", "scheduled"),
         is_floor(1602, 100000 + q17["net"], F(v02 / sd18), "136.00"), D[18])
for cls in ("G-data", "G-halt"):
    f.case("series with that session, " + cls, "Three sessions, %s to %s. The first two gain. In the "
           "third bar 09:30 is missing, %s." % (D[17], D[19], cls),
           {D[17]: D17, D[18]: D18, D[19]: day(*(D19s + [("10:31", "10:31", "145.20", 1)]),
                                               omit=["09:30"])}, cal=19, closes=CALM,
           gaps=[[D[19], "09:30", cls]],
           halts=[{"date": D[19], "start": "09:30:00", "end": "09:31:00"}]
           if cls == "G-halt" else None)
    for specs, t1, t2, rn, fl, txt in (
            (["B0-paper", "B1-paper"], p17, p18, r_paper(D[17]), [], ""),
            (["B2-paper"], q17, q18, r_paper(D[17]), [], "Day 17: 0.02/sd = %.5f; day 18: %.5f. "
             % (lev, v02 / sd18)),
            (EXEC, x17, x18, r_exec(D[17]), SX, "")):
        A2 = 100000 + t1["net"]
        A3 = A2 + t2["net"]
        ra, rb = t1["net"] / 100000, t2["net"] / A2
        if cls == "G-data":
            s3 = ses([], [DQ], A=A3, status="unpriced", ctx=OI)
            ce = {"class": "incomplete", "n_sessions": 3, "n_priced": 2, "n_unpriced": 1,
                  "unpriced_own": [D[19]], "unpriced_equity_only": [], "equity_unknown_from": None,
                  "headline": None, "descriptive": dict(figures([ra, rb]), n=2, of=3),
                  "or_low": figures([ra, rb, min(ra, rb)]),
                  "or_high": figures([ra, rb, max(ra, rb)])}
            w = "The third session is unpriced: the cell is incomplete and has no headline figure. "
        else:
            s3 = ses([], [OV], A=A3)
            ce = {"class": "complete", "n_sessions": 3, "n_priced": 3, "n_unpriced": 0,
                  "unpriced_own": [], "headline": figures([ra, rb, F(0)]), "descriptive": None,
                  "or_low": None, "or_high": None}
            w = "The third session is a verified no-trade day: a zero, priced. The cell is complete. "
        f.run(specs, rn, w + txt, [t1, t2],
              {D[17]: ses([t1], fl), D[18]: ses([t2], fl, A=A2), D[19]: s3}, cell=ce)
f.na(CODE, "The code files take the first bar present as the open: fixture B-13.")
f.q("Under opening_gap_record = unpriced_any with a verified class, IC-16 says the session carries "
    "data_quality_unresolved. Whether no_trade_opening_verified stands beside it (the flag column of the "
    "SPEC 2.7 table, IC-14 step 2) is not said. Written with data_quality_unresolved alone.")
f.q("equity_unknown_from when the last session of the run is the unpriced one: INTERFACE 3.5 calls it "
    "the first date read with unknown equity, and no session of the run is. Written as null.")

# ================================================================ B-26, and the day used by 26, 29, 30

T26 = day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "135.00", 1),
          ("10:00", "10:00", "135.10", 1), ("10:01", "10:28", "135.20", 1),
          ("10:29", "10:29", "136.00", 1), ("10:30", "10:30", "136.10", 1),
          ("10:31", "15:58", "136.20", 1), ("15:59", "15:59", "137.00", 1))
G26 = [("132.00", 1000, 29), ("135.00", 1, 1)]
V26 = {"10:00": vw(*G26),
       "10:30": vw(*(G26 + [("135.10", 1, 1), ("135.20", 1, 28), ("136.00", 1, 1)]))}


def d26(ref_hi, wd=WIN, sg=S64, st="complete"):
    return {"10:00": dc("135.00", sg, ref_hi, "132.00", V26["10:00"], wd, st),
            "10:30": dc("136.00", sg, ref_hi, "132.00", V26["10:30"], wd, st)}


LATEp = (1, "10:29", "136.00", "15:59", "137.00", "scheduled")      # entered at 10:30
LATEx = (1, "10:31", "136.20", "15:59", "137.00", "scheduled")
SOONp = (1, "09:59", "135.00", "15:59", "137.00", "scheduled")      # entered at 10:00
SOONx = (1, "10:01", "135.20", "15:59", "137.00", "scheduled")
aL = {"10:00": (0, "none"), "10:30": (0, "open_long")}
aS = {"10:00": (0, "open_long"), "10:30": (1, "none")}
sL, sS = {"10:00": 0, "10:30": 1}, {"10:00": 1, "10:30": 1}
ALL4 = {"b0": aL, "b1": aL, "tx": aL, "kx": aL}
C26 = with_close(STD, d16="133.50")
N26 = counts("132.00", C26, P=757, P2=1299, X2=757, C=758, CP2=1292, CM2=1203)
W26 = ("PC = 133.50, UB = 133.5 x 65/64 = 135.5859. 135.00 at 10:00 is inside (it would be above "
       "134.0625, the band without PC); 136.00 at 10:30 is above: long, held to the close.")
UNP = ses([], [DQ], status="unpriced", ctx=["previous_close"])
PCU = {"pc_status": "undefined", "PC_raw": None, "PC": None}
B152 = ["132.90", "133.60", "132.80", "133.50", 1000]
D16C = {"use": "down", "bars": {"15:52": B152}, "omit": ["15:53-15:59"]}


def unpriced_pc(fx, why, volst="unresolved", specs=None, ctx=("previous_close",)):
    """Paper and -exec files of a session whose previous close is unknown."""
    s_ = dict(ses([], [DQ], status="unpriced", ctx=ctx), **PCU)
    fx.run(["B0-paper", "B1-paper"], r_paper(), why, [], {T: s_}, cell={"class": "incomplete"})
    fx.run(["B2-paper"], r_paper(), why, [],
           {T: dict(s_, vol_window_status=volst, sigma_d=None)}, cell={"class": "incomplete"})
    fx.run(X1, r_exec(), why, [], {T: s_}, orders=[], cell={"class": "incomplete"})
    fx.run(X2, r_exec(), why, [], {T: dict(s_, vol_window_status=volst, sigma_d=None)}, orders=[],
           cell={"class": "incomplete"})


def code_runs(fx, why, N_, rows, pc, ds_, sg, status="resolved", d16=None, cls="auto"):
    """The four code files on day 17, and the status of day 16 when stated."""
    for specs, k_, dv in ((C1, "C", None), ([CODE[2]], "CP2", "sp"), ([CODE[3]], "CM2", "sm")):
        tr = [tc(r, N_[k_]) for r in rows]
        lab = [LAB_IN] if status == "unresolved" else []
        s_ = {}
        if d16 is not None:
            s_[D[16]] = {"literal_row": "processed", "literal_input_status": d16, "orders": 0,
                         "net": 0, "aum": 100000,
                         "labels": [LAB_IN] if d16 == "unresolved" else [],
                         "flags": LIU if d16 == "unresolved" else []}
            if d16 == "unresolved":
                lab = [LAB_EQ] + lab
        s_[T] = cses(tr, N_[k_], N_["O"], pc, dvol=N_[dv] if dv else None, b2=bool(dv),
                     status=status, labels=lab)
        fx.run(specs, R_CODE, why + " " + N_["t" + k_] + ".", tr, s_, {T: signals(ds_, sg)},
               cell={"withheld": "F-B12",
                     "class": "incomplete" if "unresolved" in (status, d16) else None})


f = fixture("B-26", "The last regular bar of session t - 1 is missing; the latest is 15:52")
GH = [{"date": D[16], "start": "15:53:00", "end": None}]
for cls in ("G-halt", "G-notrade"):
    f.case(cls + " for every minute from 15:53", "Session 16 has no bar from 15:53 on, every minute %s. "
           "Bar 15:52 closes at 133.50 (open 132.90, bar before it 128.00). " % cls + CODE_NOTE,
           {D[16]: D16C, T: T26}, closes=C26, gaps=[[D[16], "15:53-15:59", cls]],
           halts=GH if cls == "G-halt" else None)
    eleven(f, "No trade printed after bar 15:52, so its close is the previous close. " + W26, N26,
           [LATEp], [LATEp], [LATEx], [LATEx], [LATEp], "133.50", d26("133.50"), ALL4, sL,
           flags=["pc_carried"], pcs="carried", only=PAPER + EXEC)
    code_runs(f, "The listing takes the last bar present that day, 15:52: the same figure. Every absence "
              "is a verified market fact: resolved. " + W26, N26, [LATEp], "133.50", d26("133.50"), sL,
              d16="resolved")
    NTP, NTV = "no_trade_pc_undefined", "no_trade_vol_undefined"
    ws = ("pc_rule = strict: case 2 is not used, PC is undefined on verified evidence, no trading in t, "
          "zero return.")
    s_ = dict(ses([], [NTP]), **PCU)
    f.run(["B0-paper", "B1-paper"], r_paper(pc_rule="strict"), ws, [], {T: s_})
    f.run(X1, r_exec(pc_rule="strict"), ws, [], {T: s_}, orders=[])
    s_ = dict(ses([], [NTP, NTV]), vol_window_status="undefined_market_fact", sigma_d=None, **PCU)
    ws += (" The same close is absent_verified in the volatility window (SPEC 4.9), so both facts hold "
           "and both are flagged (IC-14).")
    f.run(["B2-paper"], r_paper(pc_rule="strict"), ws, [], {T: s_})
    f.run(X2, r_exec(pc_rule="strict"), ws, [], {T: s_}, orders=[])
for nm, gp in (("one minute is a data gap", [[D[16], "15:53-15:55", "G-notrade"],
                                             [D[16], "15:56", "G-data"],
                                             [D[16], "15:57-15:59", "G-notrade"]]),
               ("the last minute has no class", [[D[16], "15:53-15:58", "G-notrade"]])):
    f.case(nm, "The same bars. " + ("Minute 15:56 is G-data, the other six G-notrade." if len(gp) > 1
                                    else "Minute 15:59 is not in the gap table; 15:53 to 15:58 are "
                                    "G-notrade."), {D[16]: D16C, T: T26}, closes=C26, gaps=gp)
    unpriced_pc(f, "One minute without evidence is enough: PC is unknown, nothing is put in its place, "
                "and the session has no recorded return.")
    code_runs(f, "The literal figure is unchanged: the listing uses the 15:52 close. The input is a data "
              "gap, so days 16 and 17 are unresolved, and day 17 also reads the equity that day 16 "
              "wrote. " + W26, N26, [LATEp], "133.50", d26("133.50"), sL, status="unresolved",
              d16="unresolved")
f.case("bars of session t - 2 changed", "As the G-notrade case, with bars 15:30 to 15:59 of session 15 "
       "at 140.00.", {D[15]: {"use": "up", "segments": [["15:30", "15:59", "140.00", 1000]]},
                      D[16]: D16C, T: T26}, closes=C26, gaps=[[D[16], "15:53-15:59", "G-notrade"]])
w = "PC_raw does not depend on session t - 2: still the 15:52 close of t - 1, 133.50. "
eleven(f, w, N26, [LATEp], [LATEp], [LATEx], [LATEx], [], "133.50", d26("133.50"), ALL4,
       flags=["pc_carried"], pcs="carried", only=["B0-paper", "B1-paper"] + X1)
s_ = {"status": "priced", "pc_status": "carried", "PC_raw": F("133.50"), "PC": F("133.50"),
      "vol_window_status": "complete"}
f.run(["B2-paper"], r_paper(), w + "The close of t - 2 does enter this file's volatility, so its size "
      "is not stated here.", None, {T: s_})
f.run(X2, r_exec(), w + "The close of t - 2 does enter this file's volatility, so its size is not "
      "stated here.", None, {T: s_})

# ================================================================ B-27

f = fixture("B-27", "The last regular bar of t - 1 exists and its close is invalid, or far")
T27 = day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "135.00", 1),
          ("10:00", "10:00", "135.10", 1), ("10:01", "10:28", "135.20", 1),
          ("10:29", "10:29", "129.00", 1), ("10:30", "10:30", "128.90", 1),
          ("10:31", "15:58", "128.80", 1), ("15:59", "15:59", "128.00", 1))
V27 = {"10:00": vw(*G26),
       "10:30": vw(*(G26 + [("135.10", 1, 1), ("135.20", 1, 28), ("129.00", 1, 1)]))}
SH27p = (-1, "10:29", "129.00", "15:59", "128.00", "scheduled")
SH27x = (-1, "10:31", "128.80", "15:59", "128.00", "scheduled")


def d16b(last):
    return {"use": "down", "bars": {"15:58": bar("131.00", 1000), "15:59": last}}


for nm, last, txt in (
        ("zero", ["132.00", "132.50", "0.00", "0.00", 1000], "0.00"),
        ("negative", ["132.00", "132.50", "-5.00", "-5.00", 1000], "-5.00"),
        ("not a number", ["132.00", "132.50", "131.50", "NaN", 1000], "NaN"),
        ("outside the bar's range", ["132.00", "132.50", "131.50", "133.50", 1000],
         "133.50, above the bar's high of 132.50")):
    f.case(nm, "Bar 15:59 of session 16 opens at 132.00 and its close is %s. Bar 15:58 closes at "
           "131.00. In t the price is 135.00 at 10:00 and 129.00 at 10:30. " % txt + CODE_NOTE,
           {D[16]: d16b(last), T: T27})
    unpriced_pc(f, "An invalid close is unknown (case 4). It is not repaired and not replaced by the "
                "open, high or low of its bar, or by an earlier close, any of which would have given a "
                "trade in t.")
    if nm == "zero":
        cz = with_close(STD, d16="0.00")
        sp0, sm0 = stdev(pick(cz, VOL_PY), 13), stdev(pick(cz, VOL_MAT), 14)
        nz = {"O": "132.00", "C": 758, "CP2": is_round(1292, 100000, F(v02 / sp0), "132.00"),
              "CM2": is_round(59, 100000, F(v02 / sm0), "132.00"), "sp": sp0, "sm": sm0,
              "tC": N_STD["tC"], "tCP2": N_STD["tCP2"],
              "tCM2": "The return of day 16 is 0/130.50 - 1 = -1: sd = %.8f, 59 = round(100000 x %.5f "
                      "/ 132), and the $0.35 minimum applies to each order" % (sm0, v02 / sm0)}
        dz = {"10:00": dc("135.00", S64, "132.00", "0.00", V27["10:00"]),
              "10:30": dc("129.00", S64, "132.00", "0.00", V27["10:30"])}
        code_runs(f, "The listing uses the close as it stands: PC = 0, UB = 134.0625, LB = 0. Long at "
                  "10:00; at 10:30 129.00 is below neither band, so the signal is 0 and the long is "
                  "closed. The input is invalid: unresolved, on day 16 (its own bar) and day 17.", nz,
                  [(1, "09:59", "135.00", "10:29", "129.00", "signal")], "0.00", dz,
                  {"10:00": 1, "10:30": 0}, status="unresolved", d16="unresolved")
    if nm.startswith("outside"):
        dz = {"10:00": dc("135.00", S64, "133.50", "132.00", V27["10:00"]),
              "10:30": dc("129.00", S64, "133.50", "132.00", V27["10:30"])}
        code_runs(f, "The listing uses the close as it stands: PC = 133.50, UB = 135.5859, LB = "
                  "129.9375. Nothing at 10:00, short at 10:30. The input is invalid: unresolved.", N26,
                  [SH27p], "133.50", dz, {"10:00": 0, "10:30": -1}, status="unresolved",
                  d16="unresolved")
cf_ = with_close(STD, d16="150.00")
N = counts("132.00", cf_, P=757, P2=367, X2=367, C=758, CP2=1292, CM2=380)
f.case("valid and far from the bar before", "Bar 15:59 of session 16 opens at 131.00 and closes at "
       "150.00, inside its own range. The bar before closed at 131.00.",
       {D[16]: d16b(["131.00", "150.00", "131.00", "150.00", 1000]), T: T27}, closes=cf_)
dz = {"10:00": dc("135.00", S64, "150.00", "132.00", V27["10:00"]),
      "10:30": dc("129.00", S64, "150.00", "132.00", V27["10:30"])}
a = {"10:00": (0, "none"), "10:30": (0, "open_short")}
eleven(f, "No outlier test: PC = 150.00, UB = 150 x 65/64 = 152.34375. 135.00 at 10:00 is inside; "
       "129.00 at 10:30 is below LB = 129.9375: short.", N, [SH27p], [SH27p], [SH27x], [SH27x],
       [SH27p], "150.00", dz, {"b0": a, "b1": a, "tx": a, "kx": a}, {"10:00": 0, "10:30": -1})
f.q("Code files with a close that is not a number in the last bar of t - 1. SPEC 4.10 calls NOT "
    "VERIFIED whether a loader drops such a row first, and gives no value for max(open, missing) and "
    "min(open, missing) in either language. No code output is written for the NaN case, nor for the "
    "negative close, which adds nothing to the zero case.")

# ================================================================ B-28

f = fixture("B-28", "Session t - 1 closed at 13:00 and the file holds later vendor bars")
T28 = day(("09:30", "09:58", "132.00", 1000), ("09:59", "09:59", "135.00", 1),
          ("10:00", "10:00", "135.10", 1), ("10:01", "10:58", "135.20", 1),
          ("10:59", "10:59", "139.00", 1), ("11:00", "11:00", "139.10", 1),
          ("11:01", "15:58", "139.20", 1), ("15:59", "15:59", "140.00", 1))
V28 = {"10:00": vw(*G26),
       "11:00": vw(*(G26 + [("135.10", 1, 1), ("135.20", 1, 58), ("139.00", 1, 1)]))}
pr = (1, "09:59", "135.00", "15:59", "140.00", "scheduled")
ex = (1, "10:01", "135.20", "15:59", "140.00", "scheduled")
cp = (1, "10:59", "139.00", "15:59", "140.00", "scheduled")
a = {"10:00": (0, "open_long"), "11:00": (1, "none")}
D16V = {"use": "up", "bars": {"15:59": bar("136.00", 1000)}}
dk = {"10:00": dc("135.00", S64, "136.00", "132.00", V28["10:00"]),
      "11:00": dc("139.00", S64, "136.00", "132.00", V28["11:00"])}
WC28 = ("The listing knows no calendar: PC is the close of bar 15:59, 136.00, UB = 136 x 65/64 = "
        "138.125. 135.00 at 10:00 is inside; 139.00 at 11:00 is above: long. ")
c = with_close(STD, d16="130.00")
N = counts("132.00", c, P=757, P2=1527, X2=757, C=758, CP2=1292, CM2=982, code16="136.00")
f.case("bar 12:59 exists", "Session 16 closes at 13:00. Bar 12:59 closes at 130.00. The vendor's bars "
       "from 13:00 to 15:59 are in the file; bar 15:59 closes at 136.00. " + CODE_NOTE,
       {D[16]: D16V, T: T28}, early={16: "13:00"})
ds = {"10:00": dc("135.00", S64, "132.00", "130.00", V28["10:00"]),
      "11:00": dc("139.00", S64, "132.00", "130.00", V28["11:00"])}
eleven(f, "PC_raw is the close of the last regular bar, 12:59: 130.00, pc_status = last_bar. UB = 132 x "
       "65/64 = 134.0625, LB = 130 x 63/64 = 127.96875: long at 10:00.", N, [pr], [pr], [ex], [ex],
       [], "130.00", ds, {"b0": a, "b1": a, "tx": a, "kx": a}, only=PAPER + EXEC)
code_runs(f, WC28, N, [cp], "136.00", dk, {"10:00": 0, "11:00": 1})
c = with_close(STD, d16="129.00")
N = counts("132.00", c, P=757, P2=1468, X2=757, C=758, CP2=1292, CM2=982, code16="136.00")
D16M = {"use": "up", "bars": {"12:52": ["128.00", "129.20", "127.90", "129.00", 1000],
                              "15:59": bar("136.00", 1000)}, "omit": ["12:53-12:59"]}
for nm, gp in (("bar 12:59 missing, verified", [[D[16], "12:53-12:59", "G-notrade"]]),
               ("bar 12:59 missing, one data gap", [[D[16], "12:53-12:55", "G-notrade"],
                                                    [D[16], "12:56", "G-data"],
                                                    [D[16], "12:57-12:59", "G-notrade"]])):
    f.case(nm, "As above, without bars 12:53 to 12:59. Bar 12:52 closes at 129.00. "
           + ("Every missing minute is G-notrade." if len(gp) == 1 else "Minute 12:56 is G-data."),
           {D[16]: D16M, T: T28}, early={16: "13:00"}, gaps=gp)
    if len(gp) == 1:
        ds = {"10:00": dc("135.00", S64, "132.00", "129.00", V28["10:00"]),
              "11:00": dc("139.00", S64, "132.00", "129.00", V28["11:00"])}
        eleven(f, "B-26 counted to 13:00: every minute from 12:53 to the close is verified, so PC_raw is "
               "the 12:52 close, 129.00, carried. The vendor bars from 13:00 on are not used. LB = 129 x "
               "63/64 = 126.984375.", N, [pr], [pr], [ex], [ex], [], "129.00", ds,
               {"b0": a, "b1": a, "tx": a, "kx": a}, flags=["pc_carried"], pcs="carried",
               only=PAPER + EXEC)
        code_runs(f, WC28 + "The absent minutes are verified: resolved.", N, [cp], "136.00", dk,
                  {"10:00": 0, "11:00": 1}, d16="resolved")
    else:
        unpriced_pc(f, "One G-data minute between bar 12:52 and the calendar close: PC is unknown and "
                    "the session has no recorded return. The vendor bars after 13:00 are not used.")
        code_runs(f, WC28 + "The status looks at the previous close as SPEC 4.8 defines it (IC-41), and that "
                  "is unknown, so day 17 is unresolved although bar 15:59 exists; day 16 has "
                  "a data gap of its own.", N, [cp], "136.00", dk, {"10:00": 0, "11:00": 1},
                  status="unresolved", d16="unresolved")

# ================================================================ B-29

f = fixture("B-29", "The last regular bar of t - 1, in two sources")
D16P = {"use": "down", "bars": {"15:58": bar("131.00", 1000), "15:59": bar("133.50", 1000)}}
D16Q = {"use": "down", "bars": {"15:58": bar("131.00", 1000)}, "omit": ["15:59"]}


def sec(px, adjusted=False, proof=True, t="15:59"):
    return {"adjusted": adjusted, "convention_proof": proof,
            "days": {D[16]: {"bars": {t: bar(px, 1000)}}}}


GD = [[D[16], "15:59", "G-data"]]
for nm, txt, s2 in (
        ("primary has the bar, second lacks it", "The second source holds bar 15:58 only.",
         sec("131.00", t="15:58")),
        ("both have it and differ", "The second source has 131.00 for the same bar.", sec("131.00"))):
    f.case(nm, "Primary: bar 15:59 of session 16 closes at 133.50. " + txt + " " + CODE_NOTE,
           {D[16]: D16P, T: T26}, closes=C26, second=s2)
    eleven(f, "The primary value is used and no flag is set. " + W26, N26, [LATEp], [LATEp], [LATEx],
           [LATEx], [LATEp], "133.50", d26("133.50"), ALL4, sL)
f.case("primary lacks it, second has it", "Bar 15:59 of session 16 is missing in the primary source, "
       "G-data; bar 15:58 closes at 131.00. The second source, unadjusted and with a convention proof, "
       "has 133.50.", {D[16]: D16Q, T: T26}, closes=C26, gaps=GD, second=sec("133.50"))
eleven(f, "Recovered before the run: PC_raw = 133.50. " + W26, N26, [LATEp], [LATEp], [LATEx], [LATEx],
       [LATEp], "133.50", d26("133.50"), ALL4, sL, flags=[RS], pcs="recovered")
tr = [te(LATEx, 757)]
f.run(EXEC, r_exec(), "The cell of the same runs: every unpriced session was recovered.", tr,
      cell={"class": "complete_recovered", "recovered": [T], "n_priced": 1, "n_unpriced": 0})
N = counts("132.00", with_close(STD, d16="131.00"), P=757, P2=1525, X2=757, C=758, CP2=1292, CM2=1339)
ds = d26("132.00")
ds = {k: dict(x, LB=F(131) * F(63, 64)) for k, x in ds.items()}
for nm, txt, s2 in (("second holds only an adjusted series", "The second source has 133.50, in an "
                     "adjusted series.", sec("133.50", adjusted=True)),
                    ("second has no convention proof", "The second source has 133.50, unadjusted, "
                     "without a bar-convention proof.", sec("133.50", proof=False))):
    f.case(nm, "Bar 15:59 of session 16 is missing in the primary source, G-data; bar 15:58 closes at "
           "131.00. " + txt, {D[16]: D16Q, T: T26}, gaps=GD, second=s2)
    unpriced_pc(f, "That source may not be used: PC is unknown and the session has no recorded return.")
    code_runs(f, "The listing takes the last bar present, 15:58: PC = 131.00, UB = 134.0625, LB = 131 x "
              "63/64 = 128.953125. Long at 10:00. Unresolved.", N, [SOONp], "131.00", ds, sS,
              status="unresolved", d16="unresolved")

# ================================================================ B-30

f = fixture("B-30", "Session t is an ex-dividend date; PC_raw is carried, or recovered")
DIV = [{"ex_date": T, "amount": "1.50"}]
W30 = ("Paper files and .text: PC = PC_raw = 133.50, UB = 135.5859, long at 10:30. .code and the code "
       "files: PC = 133.50 - 1.50 = 132.00, subtracted once, UB = 134.0625, long at 10:00 already.")
AK = {"b0": aL, "b1": aL, "tx": aL, "kx": aS}
for nm, note, d16_day, gp, s2, fl, pcs in (
        ("PC_raw carried", "The previous close is that of B-26: bar 15:52, 133.50, the later minutes "
         "G-notrade.", D16C, [[D[16], "15:53-15:59", "G-notrade"]], None, ["pc_carried"], "carried"),
        ("PC_raw recovered", "The previous close is that of B-29: bar 15:59 from the second source, "
         "133.50.", D16Q, GD, sec("133.50"), [RS], "recovered")):
    f.case(nm, note + " A dividend of 1.50 has ex-date t. " + CODE_NOTE, {D[16]: d16_day, T: T26},
           closes=C26, gaps=gp, second=s2, divs=DIV)
    eleven(f, W30, N26, [LATEp], [LATEp], [LATEx], [SOONx], [SOONp], "133.50", d26("133.50"), AK, sS,
           decs_k=d26("132.00"), decs_c=d26("132.00"), pc_k="132.00", pc_c="132.00", flags=fl, pcs=pcs)
f.case("no amount in the record", "Bar 15:59 of session 16 exists and closes at 133.50. The record has "
       "the ex-dividend date t and no amount.", {D[16]: D16P, T: T26}, closes=C26,
       divs=[{"ex_date": T, "amount": None}])
eleven(f, "Paper files and .text read no dividend: unaffected. " + W26, N26, [LATEp], [LATEp], [LATEx],
       [], [], "133.50", d26("133.50"), ALL4, only=PAPER + ["B1-exec.text", "B2-exec.text"])
f.run(["B1-exec.code", "B2-exec.code"], r_exec(), "PC cannot be formed without the amount: undefined, as "
      "case 3 of SPEC 4.8. No recorded return.", [],
      {T: dict(ses([], [DQ], status="unpriced", ctx=["previous_close"]), PC=None)}, orders=[],
      cell={"class": "incomplete", "unpriced_own": [T]})
code_runs(f, "The listings read a missing amount as zero and trade: PC = 133.50. The input is unknown: "
          "unresolved, and unpriced outside this table under rule 4 of SPEC 4.10 (pending H-07 (a)). "
          + W26, N26, [LATEp], "133.50", d26("133.50"), sL, status="unresolved", d16="resolved")
f.withheld("Code files, case 'no amount in the record': what the unresolved session does to the count of "
           "later sessions (F-B12).")
f.q(".code with an ex-dividend date and no amount: SPEC 4.8 calls PC undefined 'as case 3', where "
    "pc_status = undefined and PC_raw is unknown; but the raw close exists and is valid, and INTERFACE "
    "3.1 keeps PC_raw and PC apart. Whether pc_status is undefined or last_bar, and whether PC_raw is "
    "133.50 or null, is left out of the expectation; PC = null is stated.")

# ================================================================ B-31

f = fixture("B-31", "Session t - 1 has no regular bar at all")
ABS = {"literal_row": "absent", "literal_aum_source": None, "shares": None, "net": None, "ret": None,
       "aum": None, "flags": []}
W31 = [D[k] for k in (15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2)]
d31 = {k: dict(x, LB=F("130.50") * (1 - S15)) for k, x in d26("132.00", W31, S15).items()}
for nm, gp, hl, ok in (
        ("verified halt for the whole session", [[D[16], "09:30-15:59", "G-halt"]],
         [{"date": D[16], "start": "09:30:00", "end": None}], True),
        ("data gap for the whole session", [[D[16], "09:30-15:59", "G-data"]], None, False),
        ("no class supplied", None, None, False)):
    f.case(nm, "Session 16 is on the calendar and the file has no bar of it. Session 15 closed at "
           "130.50. With that close t would have a signal at 10:00. " + CODE_NOTE,
           {D[16]: None, T: T26}, closes=STD[:15], kinds=KINDS[:15], gaps=gp, halts=hl)
    if ok:
        w = ("No trade printed in session 16, so there is no previous close for any system: no trading "
             "in t, zero return. The close of session 15 is not used.")
        s_ = dict(ses([], [NTP]), **PCU)
        f.run(["B0-paper", "B1-paper"], r_paper(), w, [], {T: s_}, cell={"class": "complete"})
        f.run(X1, r_exec(), w, [], {T: s_}, orders=[], cell={"class": "complete"})
        s_ = dict(ses([], [NTP, NTV]), vol_window_status="undefined_market_fact", sigma_d=None, **PCU)
        w += (" The same close is missing on verified evidence in the volatility window, so the second "
              "flag holds too (IC-14).")
        f.run(["B2-paper"], r_paper(), w, [], {T: s_}, cell={"class": "complete"})
        f.run(X2, r_exec(), w, [], {T: s_}, orders=[], cell={"class": "complete"})
    else:
        unpriced_pc(f, "The market may have traded in session 16. PC is unknown and t has no recorded "
                    "return. The close of session 15 is not used.")
    st = "resolved" if ok else "unresolved"
    for specs, n, b2 in ((C1, is_round(758, 100000, 1, "132.00"), False),
                         (CODE[2:], is_round(3030, 100000, 4, "132.00"), True)):
        tr = [tc(SOONp, n)]
        f.run(specs, R_CODE, "The listing has no row for session 16; the day before t in the file is "
              "session 15, PC = 130.50. t is day 16 of the file; its band window holds days 2 to 15, "
              "average 15/896, UB = 132 x 911/896 = 134.2098: long at 10:00. "
              + ("Volatility is undefined on the 16th day of a file: 4x, 3030 = round(400000/132)."
                 if b2 else "758 = round(100000/132)."), tr,
              {D[16]: dict(ABS, literal_input_status=st),
               T: cses(tr, n, "132.00", "130.50", status=st, b2=b2,
                       labels=[] if ok else [LAB_IN])}, {T: signals(d31, sS)},
              cell={"withheld": "F-B12", "class": None if ok else "incomplete"})
f.withheld("Code files: how the absent session 16 and the sessions after it count outside the "
           "reconciliation table (SPEC 4.10 rule 7, case C; F-B12).")

# ================================================================ all files

for f in FX:
    if f.o["fixture"] in ("B-13", "B-26", "B-27", "B-28", "B-29"):
        f.withheld("Code files: how a session with unresolved inputs changes the count of the sessions "
                   "after it, outside the reconciliation table (SPEC 4.10 rule 7, case A; F-B12).")

FX[0].q("entry_class and exit_class of a code file, in every fixture that states code-file trades. "
        "IC-36 gives the class for 'a paper or notebook file' and INTERFACE 3.2 has the field for "
        "all files; no passage names a class for the four Strategy B code files. Reading (a): "
        "idealised:same_print_as_decision, since SPEC 4.10 calls it a fill at the decision row's own "
        "close; (b): null. Left out of the trades of the code files.")

if __name__ == "__main__":
    for f in FX:
        f.write()
    print("%d files written" % len(FX))
