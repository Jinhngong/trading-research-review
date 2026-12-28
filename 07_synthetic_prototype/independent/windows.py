"""Strategy B's inputs from earlier sessions: the previous close (SPEC §4.8),
the band window (§4.5) and the daily-volatility window (§4.9)."""

from collections import namedtuple
from decimal import Decimal, localcontext
from fractions import Fraction

from .timeutil import OPEN_MIN

# kind: 'value', 'market' (undefined on verified evidence) or 'unknown'.
PrevClose = namedtuple("PrevClose", "kind status raw recovered")
# status is one of the six of §4.5; kind as above.
Observation = namedtuple("Observation", "kind status move recovered")
Band = namedtuple("Band", "status sigma dates passed_over recovered")
Vol = namedtuple("Vol", "status variance dates recovered")

INSUFFICIENT = "insufficient_history"

_ABSENT = {"G-halt": "absent_halt", "G-notrade": "absent_notrade"}


def session_close(session, pc_rule):
    """DC[s] = PC_raw[s + 1]: the seven cases of §4.8 for session s.

    Case 6 is in the session itself (calendar close, regular bars only) and
    recovery (case 7) has been applied to the table already."""
    last = session.last_minute
    bar = session.usable_bar(last)
    if bar is not None:  # cases 1 and 7
        status = "recovered" if bar.recovered else "last_bar"
        return PrevClose("value", status, bar.c, bar.recovered)
    state, _, bar = session.last_traded(last)
    if state == "none":  # case 5: every regular minute is a verified absence
        return PrevClose("market", "undefined", None, False)
    if state == "bar":   # case 2: every minute after that bar is verified
        if pc_rule == "strict":
            return PrevClose("market", "undefined", None, False)
        # IC-65: recovered, when the bar carried is a recovered one.
        return PrevClose("value", "carried", bar.c, bar.recovered)
    # Cases 3 and 4, and case 5 with one unverified minute.
    # IC-66: under `strict` too, one G-data minute after the latest bar makes
    # the previous close unknown rather than undefined by a market fact.
    return PrevClose("unknown", "undefined", None, False)


class Windows(object):
    """Window rules over the calendar sessions from history_start on.  The
    lengths come from the specification file and have no default here (IC-94)."""

    def __init__(self, market, history_start, pc_rule, window_rule=None, length=None,
                 returns=None, divisor=None):
        self.market = market
        self.start = market.index_from(history_start)
        self.pc_rule = pc_rule
        self.window_rule = window_rule
        self.length = length      # sessions in the band window
        self.returns = returns    # daily returns in the volatility window
        self.divisor = divisor    # of their variance
        self._observations = {}
        self._closes = {}

    # -- previous close ----------------------------------------------------

    def close_of(self, index):
        """The daily close of calendar session `index`."""
        if index not in self._closes:
            self._closes[index] = session_close(self.market.session(index), self.pc_rule)
        return self._closes[index]

    def previous_close(self, index):
        """PC_raw for session `index`, or None when the previous session lies
        before history_start."""
        return None if index - 1 < self.start else self.close_of(index - 1)

    # -- band window -------------------------------------------------------

    def observation(self, index, m):
        key = (index, m)
        if key not in self._observations:
            self._observations[key] = observe(self.market.session(index), m)
        return self._observations[key]

    def band(self, index, m):
        """The window that σ[t, m] reads in session `index`."""
        if self.window_rule == "W-strict":
            return self._strict(index, m)
        return self._substitute(index, m)

    def _substitute(self, index, m):
        """Scan back from t − 1; pass over market facts; stop at an unknown."""
        used, passed = [], []
        stopped = False
        candidates = 0  # values or unknown, which could fill the window
        for s in range(index - 1, self.start - 1, -1):
            seen = self.observation(s, m)
            if seen.kind != "market":
                candidates += 1
            if not stopped:
                if seen.kind == "market":
                    passed.append((s, seen))
                elif seen.kind == "unknown":
                    stopped = True
                else:
                    used.append((s, seen))
            if candidates == self.length:
                break
        if candidates < self.length:
            return Band(INSUFFICIENT, None, None, None, False)
        if stopped:
            return Band("unresolved", None, None, None, False)
        return self._formed("substituted" if passed else "complete", used, passed)

    def _strict(self, index, m):
        """The calendar sessions before t, 14 of them, and no others."""
        if index - self.start < self.length:
            return Band(INSUFFICIENT, None, None, None, False)
        used = [(s, self.observation(s, m))
                for s in range(index - 1, index - 1 - self.length, -1)]
        kinds = [seen.kind for _, seen in used]
        if "market" in kinds:
            return Band("undefined_market_fact", None, None, None, False)
        if "unknown" in kinds:
            return Band("unresolved", None, None, None, False)
        return self._formed("complete", used, [])

    def _formed(self, status, used, passed):
        dates = self.market.dates
        sigma = sum(seen.move for _, seen in used) / len(used)
        return Band(status, sigma, [dates[s] for s, _ in used],
                    [[dates[s], seen.status] for s, seen in passed],
                    any(seen.recovered for _, seen in used))

    # -- volatility window -------------------------------------------------

    def volatility(self, index):
        """V-consecutive (§4.9): the closes of the 15 calendar sessions before
        t, tested in the stated order."""
        needed = self.returns + 1
        if index - self.start < needed:
            return Vol(INSUFFICIENT, None, None, False)
        sessions = range(index - 1, index - 1 - needed, -1)  # newest first
        closes = [self.close_of(s) for s in sessions]
        kinds = [close.kind for close in closes]
        if "market" in kinds:
            return Vol("undefined_market_fact", None, None, False)
        if "unknown" in kinds:
            return Vol("unresolved", None, None, False)
        rets = [closes[i].raw / closes[i + 1].raw - 1 for i in range(self.returns)]
        mean = sum(rets) / len(rets)
        variance = sum((ret - mean) ** 2 for ret in rets) / self.divisor
        return Vol("complete", variance, [self.market.dates[s] for s in sessions],
                   any(close.recovered for close in closes))


def observe(session, m):
    """Status of one observation (s, m): the six rows of §4.5, in order."""
    if m >= session.close:                                             # 1
        return Observation("market", "absent_calendar", None, False)
    if session.day_open_verified_absent():                             # 2
        return Observation("market", _ABSENT[session.gap_class(OPEN_MIN)], None, False)
    if session.verified_absent(m):                                     # 3
        return Observation("market", _ABSENT[session.gap_class(m)], None, False)
    first = session.day_open_bar()
    bar = session.usable_bar(m)
    if first is None or bar is None:                                   # 4, 5
        return Observation("unknown", "unknown", None, False)
    recovered = first.recovered or bar.recovered                       # 6
    return Observation("value", "recovered" if recovered else "valid",
                       abs(bar.c / first.o - 1), recovered)


def square_root(value, digits=60):
    """√value as a Decimal with more digits than IC-01 asks for."""
    value = Fraction(value)
    with localcontext() as context:
        context.prec = digits
        return (Decimal(value.numerator) / Decimal(value.denominator)).sqrt()

