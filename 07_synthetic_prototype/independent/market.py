"""The data table after recovery, the exact view of one session, the evidence
for a missing minute, and halts.

Nothing is forward-filled here: a missing minute stays missing and carries only
the class that the data set states for it (SPEC §2.5, §4.5)."""

from bisect import bisect_left
from collections import namedtuple
from fractions import Fraction

from .decimals import exact, is_decimal
from .timeutil import LAST_FILE_MIN, OPEN_MIN, minute, seconds

VERIFIED = ("G-halt", "G-notrade")  # the two verified market facts (§2.5)

# A delivered row: prices as delivered (strings), and whether it was recovered.
Row = namedtuple("Row", "o h l c v recovered")
# The same row with exact prices, only when all four are valid (IC-07).
Bar = namedtuple("Bar", "o h l c v recovered")
Halt = namedtuple("Halt", "start end")  # seconds; end is None if not resumed


class InputError(ValueError):
    """The loader stops at a fault of the input (IC-80, IC-87)."""


_price_cache = {}


def price(text):
    """A decimal string above zero as a Fraction, else None (IC-07, IC-87)."""
    if text not in _price_cache:
        number = exact(text)
        _price_cache[text] = number if number is not None and number > 0 else None
    return _price_cache[text]


def exact_bar(row):
    """Row -> Bar, or None when any of the four prices is invalid (IC-07)."""
    prices = [price(text) for text in (row.o, row.h, row.l, row.c)]
    if None in prices:
        return None
    return Bar(prices[0], prices[1], prices[2], prices[3], row.v, row.recovered)


def close_in_range(bar):
    """§4.8, *invalid*: a close outside the bar's own low-to-high range."""
    return bar.l <= bar.c <= bar.h


def open_in_range(bar):
    return bar.l <= bar.o <= bar.h


def second_source_bar(row):
    """IC-92, may the bar recover a minute: all four prices valid, and both the
    open and the close in the bar's own range.  The same test for every file and
    every minute."""
    bar = exact_bar(row)
    return bar is not None and open_in_range(bar) and close_in_range(bar)


class Market(object):
    """The calendar, the bars after recovery, the gap classes and the halts."""

    def __init__(self, data, strategy):
        self.strategy = strategy
        self.calendar = [(date, minute(close)) for date, close in data["calendar"]]
        self.dates = [date for date, _ in self.calendar]
        self.close_of = dict(self.calendar)
        self.classes = {(date, minute(time)): name
                        for date, time, name in data.get("gaps") or []}
        self.halts = {}
        for halt in data.get("halts") or []:
            end = halt.get("end")
            self.halts.setdefault(halt["date"], []).append(
                Halt(seconds(halt["start"]), None if end is None else seconds(end)))
        self.dividends = _load_dividends(data.get("dividends") or [])
        self.ssr = {}
        for record in data.get("ssr") or []:
            self.ssr.setdefault(record["date"], []).append(record)
        self.rows = _load_rows(data["primary"])
        self._recover(data.get("second"))
        self._views = {}

    # -- recovery ---------------------------------------------------------

    def _recover(self, second):
        """Recovery from the second source, before any rule runs (VAL §8.5,
        IC-08, IC-09).  Regular minutes of calendar sessions only."""
        # IC-63: a source that cannot be used neither recovers nor contradicts.
        # AMBIGUOUS: (AMB-59) IC-80 stops at an invalid volume and IC-63 says such a source is not used at all; its rows are not read, so their volumes are not tested either.
        if not second or second["adjusted"] or not second["convention_proof"]:
            return
        for date, rows in _load_rows(second["rows"]).items():
            if date not in self.close_of:
                continue
            for m, row in rows.items():
                # IC-92: "in any minute of a regular session".
                if OPEN_MIN <= m < self.close_of[date]:
                    self._use_second(date, m, row)

    def _use_second(self, date, m, row):
        """One regular minute for which the second source has a bar."""
        # IC-64: inside a halt record the bar neither recovers the minute nor
        # changes its class; an invalid primary bar is no exception.
        if self.halt_covering(date, m):
            return
        held = self.rows.get(date, {}).get(m)
        if held is not None and not self.row_invalid(m, held):
            return  # the primary value is used (§4.8)
        # §4.8 [Q5], IC-92: any bar contradicts G-notrade, for every file; one
        # that passes recovers the minute, whatever its class was (IC-08).
        if self.classes.get((date, m)) == "G-notrade":
            self.classes[date, m] = "G-data"
        if second_source_bar(row):
            self.rows.setdefault(date, {})[m] = row._replace(recovered=True)

    def row_invalid(self, m, row):
        """Would a rule of this strategy count the bar as missing? (IC-07)"""
        bar = exact_bar(row)
        if bar is None:
            return True
        if self.strategy == "A":
            return False  # IC-07: "No other test is made."
        return not close_in_range(bar) or (m == OPEN_MIN and not open_in_range(bar))

    # -- evidence ---------------------------------------------------------

    def halt_covering(self, date, m):
        """The halt record that covers all of minute m, or None (§2.6, IC-19).
        When two records cover it, the one that ends later: trading resumes
        only after both.  Records that touch are not joined (IC-84)."""
        covering = [halt for halt in self.halts.get(date, ())
                    if halt.start <= m * 60
                    and (halt.end is None or halt.end >= (m + 1) * 60)]
        if not covering:
            return None
        return max(covering, key=lambda h: (h.end is None, h.end or 0))

    def stated_class(self, date, m):
        """Class of a missing minute as the evidence supports it, or None.
        It is never inferred from the gap (§2.5)."""
        name = self.classes.get((date, m))
        if name == "G-halt" and self.halt_covering(date, m) is None:
            return "G-data"  # IC-19
        # IC-64: a minute listed G-notrade inside a halt record keeps its class.
        return name

    # -- sessions ---------------------------------------------------------

    def session(self, index):
        """The exact view of calendar session `index`."""
        if index not in self._views:
            date, close = self.calendar[index]
            self._views[index] = Session(self, index, date, close)
        return self._views[index]

    def index_from(self, date):
        """Index of the first calendar session on or after `date`."""
        return bisect_left(self.dates, date)

    def dividend(self, date):
        """(amount, known) for the ex-dividend date `date`; 0 when none."""
        amount = self.dividends.get(date, "0")
        return (None, False) if amount is None else (Fraction(amount), True)


def _load_dividends(records):
    """{ex-dividend date: amount as delivered, or None when it is missing}."""
    amounts = {}
    for record in records:
        date, amount = record["ex_date"], record["amount"]
        if date in amounts:  # IC-87: add up or replace is not for us to guess
            raise InputError("two dividend records for " + date)
        # Another form of an amount is a fault of the input, not defined further (IC-87).
        if amount is not None and not is_decimal(amount):
            raise InputError("dividend amount %r on %s" % (amount, date))
        amounts[date] = amount
    return amounts


def _load_rows(rows):
    table = {}
    for date, time, o, h, l, c, volume in rows:
        # IC-07, IC-80: an invalid volume is an error and not a refused run.
        if isinstance(volume, bool) or not isinstance(volume, int) or volume <= 0:
            raise InputError("volume %r at %s %s" % (volume, date, time))
        # A price that is no string: a fault of the input, not defined further (IC-87).
        if not all(isinstance(text, str) for text in (o, h, l, c)):
            raise InputError("a price that is no string at %s %s" % (date, time))
        m = minute(time)
        if OPEN_MIN <= m <= LAST_FILE_MIN:
            # Two rows for one minute break the form of the data and are for the audit at
            # R2 to find (IC-87); here the last one counts.
            table.setdefault(date, {})[m] = Row(o, h, l, c, volume, False)
    return table


class Session(object):
    """Exact view of one calendar session: regular minutes only (§0)."""

    def __init__(self, market, index, date, close):
        self.market = market
        self.index = index
        self.date = date
        self.close = close          # T_close, minutes
        self.last_minute = close - 1  # the last regular bar
        self.bars = {}
        self.invalid = set()
        for m, row in market.rows.get(date, {}).items():
            if not OPEN_MIN <= m < close:
                continue
            bar = exact_bar(row)
            if bar is None:
                self.invalid.add(m)
            else:
                self.bars[m] = bar

    def bar(self, m):
        """The bar, or None when it is missing or counts as missing (IC-07)."""
        return self.bars.get(m)

    def gap_class(self, m):
        """Class of a minute whose bar is missing; None when unclassified.  A
        minute at or after the close is no minute of the session and has none,
        whatever the data set lists for it (INTERFACE §3.4)."""
        if m >= self.close:
            return None
        if m in self.invalid:
            return "G-data"  # IC-07
        return self.market.stated_class(self.date, m)

    def verified_absent(self, m):
        return m not in self.bars and self.gap_class(m) in VERIFIED

    # -- a bar as the rules read it: Strategy B tests its close (IC-07) ------

    def usable_bar(self, m):
        """The bar, or None when it counts as missing.  In Strategy B a close
        outside its own range does that for every rule that reads the bar: the
        decision price, VWAP, a fill reference and the scheduled exit.  An open
        outside its range is used as delivered, except as Oday."""
        bar = self.bars.get(m)
        if bar is not None and self.market.strategy == "B" and not close_in_range(bar):
            return None
        return bar

    def usable_class(self, m):
        """Class of a minute that has no usable bar."""
        if m in self.bars:
            return "G-data"  # the bar is there and its close is invalid (IC-07)
        return self.gap_class(m)

    def last_traded(self, m):
        """Last traded close at the end of minute m (§2.6, §4.8, IC-28).

        Returns (state, minute, bar): 'bar' with the latest existing bar when
        every later minute up to m is a verified absence; 'unknown' when one is
        not; 'none' when the session has no bar and every minute is verified."""
        k = m
        while k >= OPEN_MIN:
            bar = self.usable_bar(k)
            if bar is not None:
                return "bar", k, bar
            if self.usable_class(k) not in VERIFIED:
                return "unknown", None, None
            k -= 1
        return "none", None, None

    def day_open_bar(self):
        """Bar 09:30 as an opening input of Strategy B, else None (IC-07)."""
        bar = self.bars.get(OPEN_MIN)
        return bar if bar is not None and open_in_range(bar) else None

    def day_open_verified_absent(self):
        return self.verified_absent(OPEN_MIN)

    # -- halts -------------------------------------------------------------

    def halt_known(self, decision_ts, feed_delay):
        """IC-17: the notice has arrived and the halt is in force."""
        for halt in self.market.halts.get(self.date, ()):
            if (halt.start + feed_delay <= decision_ts and halt.start <= decision_ts
                    and (halt.end is None or decision_ts < halt.end)):
                return True
        return False
