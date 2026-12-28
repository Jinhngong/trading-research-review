"""The four Strategy B code files (SPEC §4.10): the reconciliation table only.

The literal result is IEEE doubles in the order of the listing, quirks
included.  Beside it stands `literal_input_status`, which is formed from the
calendar, the bars after recovery and the gap classes (IC-41).  Nothing that
rests on F-B12 is written (IC-42)."""

import math
from bisect import bisect_left, bisect_right
from collections import namedtuple

from .decimals import double
from .notebooks import file_days
from .record import Trade, divide, number
from .timeutil import OPEN_MIN, bar_name
from .windows import Windows

NAN = float("nan")
WINDOW = 14          # rolling(window=14); movmean over 14 rows
MIN_PERIODS = 13     # pandas min_periods; MATLAB blanks the first 13 results
TRADE_FREQ = 30
FILL = "idealised:same_print_as_decision"  # IC-47

UNRESOLVED_LABEL = "literal, inputs unresolved"
CARRIED_LABEL = "literal, equity from an unresolved session"
RESTART_LABEL = "literal, equity restarted after a skipped row"

# One day of the file, in doubles.  `sigma` is the listing's sigma_open for each
# row; `window_start` the day index of the oldest row in that row's window.
Day = namedtuple("Day", "date minutes o h l c v sigma window_start vol")


def run_code_file(config, market):
    listing = _Listing(config, market)
    listing.run()
    return listing.output()


def is_decision_row(m):
    """The minute count is 1 at 09:30; a decision row is a multiple of 30."""
    return (m - OPEN_MIN + 1) % TRADE_FREQ == 0


def prepare_days(raw_days, matlab, with_vol):
    """The first pass of both listings: moves, sigma_open, daily returns and
    volatility.  Day index d counts from 0."""
    days = []
    by_minute = {}  # minute -> [(day index, move)], rows present, in date order
    returns = []
    for d, (date, rows) in enumerate(raw_days):
        minutes = [m for m, _ in rows]
        o, h, l, c = ([double(getattr(row, name)) for _, row in rows] for name in "ohlc")
        sigma, starts = [], []
        for m in minutes:
            earlier = by_minute.get(m, [])
            sigma.append(_band_average(earlier, matlab))
            starts.append(earlier[-WINDOW:][0][0] if earlier else None)
        # The first day's move and the first return are never computed (§4.10).
        for m, close in zip(minutes, c):
            move = abs(divide(close, o[0]) - 1) if d else NAN
            by_minute.setdefault(m, []).append((d, move))
        returns.append(divide(c[-1], days[-1].c[-1]) - 1 if d else NAN)
        vol = _volatility(returns, d, matlab) if with_vol else NAN
        days.append(Day(date, minutes, o, h, l, c, [row.v for _, row in rows], sigma,
                        starts, vol))
    return days


def _band_average(earlier, matlab):
    """The rolling average lagged one row.  Python needs 13 moves among the up
    to 14 earlier rows; MATLAB needs 14 earlier rows and one move.  Plain mean
    in date order (IC-03)."""
    if matlab and len(earlier) < WINDOW:
        return NAN
    moves = [move for _, move in earlier[-WINDOW:] if not math.isnan(move)]
    if len(moves) < (1 if matlab else MIN_PERIODS):
        return NAN
    return sum(moves) / len(moves)


def _vol_slice(d, matlab):
    """Returns read for day index d, as a half-open range of day indices, or
    None while the guard is false (`d > 14` from 0; `d > 15` from 1)."""
    if d <= 14:
        return None
    # Python iloc[d-15:d-1]; MATLAB (d-15:d-1) counted from 1 with both ends in,
    # which is the same start and one return more.
    return (d - 15, d) if matlab else (d - 15, d - 1)


def _volatility(returns, d, matlab):
    """std with divisor n − 1; a missing return makes it missing."""
    window = _vol_slice(d, matlab)
    if window is None:
        return NAN
    values = returns[window[0]:window[1]]
    mean = sum(values) / len(values)
    return math.sqrt(sum((x - mean) ** 2 for x in values) / (len(values) - 1))


def round_shares(x, matlab):
    """Python rounds a half to even, MATLAB away from zero (§4.10)."""
    if not math.isfinite(x):
        return NAN  # the unverified case at the end of §4.10; no fixture
    if not matlab:
        return round(x)
    whole = math.floor(abs(x))
    if abs(x) - whole >= 0.5:
        whole += 1
    return whole if x >= 0 else -whole


class _Listing(object):
    def __init__(self, config, market):
        fixed = config.fixed
        self.config = config
        self.market = market
        self.matlab = fixed["listing"] == "MATLAB"
        self.with_vol = fixed["sizing_type"] == "vol_target"
        self.target_vol = float(fixed["target_vol"])
        self.max_leverage = float(fixed["max_leverage"])
        self.commission = float(fixed["commission_per_share"])
        self.min_commission = float(fixed["min_commission_per_order"])
        self.A_0 = float(config.A_0)
        self.days = prepare_days(file_days(config, market, False), self.matlab,
                                 self.with_vol)
        # For the audit, which reads single observations and daily closes (IC-41).
        # A code file has no pc_rule: a carried close is known, as in §4.8.
        self.windows = Windows(market, config.history_start, "carry_verified")
        self.rows, self.trades, self.decisions = {}, [], []

    # -- the day loop --------------------------------------------------------

    def run(self):
        aum = []          # the AUM column, as the listing holds it
        written = []      # was the row written by a processed day?
        tainted = False   # the row last read holds an unresolved result
        restarted = False
        for d, day in enumerate(self.days):
            if d == 0:
                aum.append(self.A_0)
                written.append(False)
                self.rows[day.date] = self._blank(day, "not_in_loop", None)
                continue
            status = self._input_status(d)
            if self._skipped(day):
                aum.append(self.A_0)
                written.append(False)
                restarted = restarted or any(written)
                tainted = False  # the starting capital holds no earlier result
                self.rows[day.date] = self._blank(day, "skipped", status)
                continue
            row = self._process(d, aum[d - 1])
            row["literal_input_status"] = status
            row["literal_aum_source"] = "written" if written[d - 1] else "unwritten"
            labels = []
            if status == "unresolved":
                labels.append(UNRESOLVED_LABEL)
                row["flags"] = ["literal_input_unresolved"]
            if tainted:
                labels.append(CARRIED_LABEL)
            if restarted:
                labels.append(RESTART_LABEL)
            row["labels"] = sorted(labels)
            tainted = tainted or status == "unresolved"
            aum.append(row.pop("_aum"))
            written.append(True)
            self.rows[day.date] = row

    def _skipped(self, day):
        """The two skip tests are different (§4.10)."""
        if self.matlab:
            return math.isnan(day.sigma[0])
        return all(math.isnan(value) for value in day.sigma)

    def _blank(self, day, kind, status):
        """A row the loop did not write: a missing return and AUM_0."""
        row = _empty_row(day.date, kind)
        row.update(aum=self.A_0, literal_input_status=status,
                   spy_dvol=number(day.vol) if self.with_vol else None)
        if status == "unresolved":
            row["flags"] = ["literal_input_unresolved"]  # IC-42, skipped days too
        return row

    def _process(self, d, previous_aum):
        """One processed day, in the coded order (§4.10, signal to result)."""
        day = self.days[d]
        prev_close = self.days[d - 1].c[-1] - self._dividend(day.date)
        day_open = day.o[0]
        signals = self._signals(day, prev_close, day_open)
        exposure = _exposure(day.minutes, signals)
        shares = self._shares(previous_aum, day_open, day.vol)
        gross = _sum_omitting_missing(
            exposure[i] * (day.c[i] - day.c[i - 1]) for i in range(1, len(day.c))) * shares
        padded = exposure + [0]
        orders = sum(abs(padded[i + 1] - padded[i]) for i in range(len(exposure)))
        per_order = max(self.min_commission, self.commission * shares)
        commission = orders * per_order
        net = gross - commission
        self._list_trades(day, exposure, shares, per_order)
        row = _empty_row(day.date, "processed")
        row.update(aum_read=number(previous_aum), shares=number(shares), orders=orders,
                   gross=number(gross), commission=number(commission), net=number(net),
                   ret=number(divide(net, previous_aum)), aum=number(previous_aum + net),
                   spy_dvol=number(day.vol) if self.with_vol else None,
                   prev_close_adjusted=number(prev_close), Oday=number(day_open),
                   _aum=previous_aum + net)
        return row

    def _dividend(self, date):
        """A missing amount is zero in both listings (§4.8)."""
        return float(self.market.dividends.get(date) or "0")

    def _shares(self, equity, day_open, vol):
        size = divide(equity, day_open)
        if self.with_vol:
            # 4x where the volatility is missing (§4.10) or zero (IC-68).
            size = size * (self.max_leverage if math.isnan(vol) or vol == 0
                           else min(self.target_vol / vol, self.max_leverage))
        return round_shares(size, self.matlab)

    def _signals(self, day, prev_close, day_open):
        """Bands and VWAP at every row; the signal at each.  Records the
        decision rows that have a later row (INTERFACE §3.3)."""
        signals = []
        volume_price = volume = 0.0
        last = len(day.minutes) - 1
        for i, m in enumerate(day.minutes):
            # A price that is not a number stays in the running sum.  IC-69: no
            # figure is asserted from such a day on.
            volume_price += day.v[i] * ((day.h[i] + day.l[i] + day.c[i]) / 3)
            volume += day.v[i]
            vwap = volume_price / volume
            upper = max(day_open, prev_close) * (1 + day.sigma[i])
            lower = min(day_open, prev_close) * (1 - day.sigma[i])
            close = day.c[i]
            # A comparison with a missing band is false: the signal is zero.
            signal = 0
            if close > upper and close > vwap:
                signal = 1
            elif close < lower and close < vwap:
                signal = -1
            signals.append(signal)
            if is_decision_row(m) and i < last:
                self.decisions.append({
                    "date": day.date, "tau": bar_name(m + 1), "p": number(close),
                    "sigma": number(day.sigma[i]), "UB": number(upper),
                    "LB": number(lower), "vwap": number(vwap), "signal": signal})
        return signals

    def _list_trades(self, day, exposure, shares, per_order):
        """The positions behind the exposure column.  A signal at row i − 1 is
        the exposure of row i, priced at the close of row i − 1."""
        count = None if isinstance(shares, float) else shares
        trade = None
        for i in range(1, len(exposure)):
            if exposure[i] == exposure[i - 1]:
                continue
            close, m = day.c[i - 1], day.minutes[i - 1]
            if trade is not None:
                trade.close(m, close, close, FILL, "signal")
            trade = None
            if exposure[i]:
                trade = Trade(day.date, exposure[i], count, m, close, close, FILL)
                self.trades.append((trade, per_order))
        if trade is not None:  # the appended zero closes the last position
            trade.close(day.minutes[-1], day.c[-1], day.c[-1], FILL, "scheduled")

    # -- the status of the inputs (§4.10 rule 2, IC-41) ------------------------

    def _input_status(self, d):
        date = self.days[d].date
        if date not in self.market.close_of:
            # IC-70: a day of the file without a session record or a status.
            return None
        index = self.market.index_from(date)
        unknown = (self._invalid_price(date) or self._band_unknown(d, index)
                   or self._day_unknown(index)
                   or self.windows.close_of(index - 1).kind == "unknown"
                   or not self.market.dividend(date)[1]
                   or self._vol_unknown(d))
        return "unresolved" if unknown else "resolved"

    def _invalid_price(self, date):
        """IC-41, IC-69: a price that IC-07 calls invalid in any row of the day
        that the listing keeps, used or not, also after an early close."""
        return any(self.market.row_invalid(m, row)
                   for m, row in self.market.rows[date].items())

    def _band_unknown(self, d, index):
        """Every calendar session from the oldest row in the window to t − 1,
        at each decision row that has a later row."""
        # IC-82: from the oldest row, also at the start of the file.
        day = self.days[d]
        for i, m in enumerate(day.minutes[:-1]):
            start = day.window_start[i]
            if not is_decision_row(m) or start is None:
                continue
            first = bisect_left(self.market.dates, self.days[start].date)
            if any(self.windows.observation(s, m).kind == "unknown"
                   for s in range(first, index)):
                return True
        return False

    def _day_unknown(self, index):
        """Bar 09:30 and every regular minute of the day."""
        session = self.market.session(index)
        if session.day_open_bar() is None and not session.day_open_verified_absent():
            return True
        return any(session.usable_bar(m) is None
                   and session.usable_class(m) not in ("G-halt", "G-notrade")
                   for m in range(OPEN_MIN, session.close))

    def _vol_unknown(self, d):
        """The closes between the oldest and the newest one the listing reads.
        The first return of the file is never set, so it reads no close."""
        window = _vol_slice(d, self.matlab) if self.with_vol else None
        if window is None:
            return False
        oldest = self.days[max(window[0] - 1, 0)].date
        newest = self.days[window[1] - 1].date
        dates = self.market.dates
        return any(self.windows.close_of(s).kind == "unknown"
                   for s in range(bisect_left(dates, oldest), bisect_right(dates, newest)))

    # -- output ----------------------------------------------------------------

    def output(self):
        dates = [date for date in self.market.dates
                 if self.config.history_start <= date <= self.config.last]
        sessions = [self.rows.get(date) or self._absent(date) for date in dates]
        # IC-88: processed days only; how a skipped or an absent one counts is
        # F-B12.
        incomplete = any(row["literal_row"] == "processed"
                         and row["literal_input_status"] == "unresolved"
                         for row in sessions)
        return {"sessions": sessions,
                "trades": [self._trade_row(trade, per_order)
                           for trade, per_order in self.trades],
                "decisions": self.decisions, "orders": [],
                "cell": {"withheld": "F-B12",
                         "class": "incomplete" if incomplete else None}}

    def _absent(self, date):
        """IC-41: resolved only when every regular minute is verified."""
        session = self.market.session(self.market.index_from(date))
        verified = all(session.verified_absent(m)
                       for m in range(OPEN_MIN, session.close))
        row = _empty_row(date, "absent")
        row["literal_input_status"] = "resolved" if verified else "unresolved"
        return row

    @staticmethod
    def _trade_row(trade, per_order):
        """Result per share before commission; net after the commission of the
        two orders, each with its minimum (INTERFACE §3.2)."""
        written = trade.as_dict(0, None, True)
        gross = trade.net(0)
        written["net"] = number(None if gross is None else gross - 2 * per_order)
        return written


def _exposure(minutes, signals):
    """Position in each row: the last decision's signal, lagged one row.  A
    zero stops the carrying, which leaves zero; the first row holds nothing."""
    exposure, held = [], 0
    for m, signal in zip(minutes, signals):
        exposure.append(held)
        if is_decision_row(m):
            held = signal
    return exposure


def _sum_omitting_missing(values):
    """np.sum over a pandas column and MATLAB's 'omitmissing' both leave out a
    missing term; the first row's difference is always one."""
    total = 0.0
    for value in values:
        if not math.isnan(value):
            total += value
    return total


def _empty_row(date, kind):
    return {"date": date, "literal_row": kind, "literal_input_status": None,
            "literal_aum_source": None, "aum_read": None, "shares": None,
            "orders": None, "gross": None, "commission": None, "net": None,
            "ret": None, "aum": None, "spy_dvol": None, "prev_close_adjusted": None,
            "Oday": None, "labels": [], "flags": []}
