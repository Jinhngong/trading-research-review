"""The three inputs Strategy B builds from earlier sessions.

SPEC 4.5 the 14-session band window, 4.8 the previous close, 4.9 the daily-volatility
window. Every status comes from the calendar, the bars held and the gap classes.
"""
from collections import namedtuple
from decimal import Decimal, localcontext
from fractions import Fraction

from .common import OPEN, VERIFIED

Close = namedtuple("Close", "status price kind bar")    # kind: value, absent, unknown
Band = namedtuple("Band", "status sigma dates passed")
Vol = namedtuple("Vol", "status sigma dates")
N = 14


def missing_kind(k):
    """Status of a missing bar in the band window."""
    return {"G-halt": "absent_halt", "G-notrade": "absent_notrade"}.get(k, "unknown")


def session_close(tab, d, pc_rule="carry_verified"):
    """PC_raw of the session after `d`, and DC of `d` itself (SPEC 4.8, 4.9)."""
    last = tab.last(d)
    b = tab.bar(d, last)
    if b is not None and tab.close_ok(b):
        return Close("recovered" if b.recovered else "last_bar", b.c, "value", last)
    unknown = Close("undefined", None, "unknown", None)
    if b is not None:                                   # bar held, close invalid: case 4
        return unknown
    m = last
    while m >= OPEN:
        b = tab.bar(d, m)
        if b is not None:
            break
        if tab.gap_class(d, m) not in VERIFIED:
            return unknown                              # case 3, or case 5 without proof
        m -= 1
    if b is None or pc_rule == "strict":                # case 5; case 2 not used
        return Close("undefined", None, "absent", None)
    if not tab.close_ok(b):
        return unknown
    return Close("carried", b.c, "value", m)


def observation(tab, s, m):
    """(status, move) of session s at minute m: the table of SPEC 4.5, in order."""
    if m >= tab.close[s]:
        return "absent_calendar", None
    first, b = tab.bar(s, OPEN), tab.bar(s, m)
    a = None if first is not None else missing_kind(tab.gap_class(s, OPEN))
    z = None if b is not None else missing_kind(tab.gap_class(s, m))
    if a and a != "unknown":
        return a, None
    if z and z != "unknown":
        return z, None
    if a or z or not tab.open_ok(first) or not tab.close_ok(b):
        return "unknown", None
    status = "recovered" if first.recovered or b.recovered else "valid"
    return status, abs(b.c / first.o - 1)


def earlier(tab, d, start):
    """Calendar sessions from history_start to t-1, newest first."""
    lo = tab.idx[start] if start in tab.idx else next(
        i for i, x in enumerate(tab.cal) if x >= start)
    return [tab.cal[i] for i in range(tab.idx[d] - 1, lo - 1, -1)]


def band_window(tab, d, m, before, rule):
    if rule == "W-strict":
        if len(before) < N:
            return Band("insufficient_history", None, None, None)
        obs = [(s,) + observation(tab, s, m) for s in before[:N]]
        if any(o[1].startswith("absent") for o in obs):
            return Band("undefined_market_fact", None, None, None)
        if any(o[1] == "unknown" for o in obs):
            return Band("unresolved", None, None, None)
        return Band("complete", sum(o[2] for o in obs) / N, [o[0] for o in obs], [])
    used, passed, stopped, held = [], [], False, 0
    for s in before:
        status, move = observation(tab, s, m)
        if status.startswith("absent"):
            if not stopped and len(used) < N:
                passed.append([s, status])
            continue
        held += 1                                       # a value, or unknown
        if status == "unknown":
            stopped = stopped or len(used) < N
        elif not stopped and len(used) < N:
            used.append((s, move))
        if held >= N and (stopped or len(used) == N):
            break
    if held < N:
        return Band("insufficient_history", None, None, None)
    if stopped:
        return Band("unresolved", None, None, None)
    return Band("substituted" if passed else "complete", sum(x[1] for x in used) / N,
                [x[0] for x in used], passed)


def exact_root(x):
    """Square root to 50 significant digits (IC-01)."""
    with localcontext() as c:
        c.prec = 60
        r = (Decimal(x.numerator) / Decimal(x.denominator)).sqrt()
        c.prec = 50
        return Fraction(+r)


def vol_window(tab, before, pc_rule):
    """V-consecutive: 15 closes, 14 one-session returns, divisor 13 (SPEC 4.9)."""
    if len(before) < N + 1:
        return Vol("insufficient_history", None, None)
    dates = before[:N + 1]
    closes = [session_close(tab, s, pc_rule) for s in dates]
    if any(c.kind == "absent" for c in closes):
        return Vol("undefined_market_fact", None, None)
    if any(c.kind == "unknown" for c in closes):
        return Vol("unresolved", None, None)
    r = [closes[i].price / closes[i + 1].price - 1 for i in range(N)]
    mean = sum(r) / N
    return Vol("complete", exact_root(sum((x - mean) ** 2 for x in r) / (N - 1)), dates)
