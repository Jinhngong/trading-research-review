"""A-nb2025 and A-nb2026 as coded (SPEC §1.3, IC-04 to IC-06, IC-43 to IC-46,
IC-89 for the target multiple of a test).

IEEE doubles, in the coded order.  Rows are counted, never clock minutes.  The
notebook knows no calendar gap: a day without rows is simply not there."""

import math

from .decimals import double
from .record import Trade, divide, number

FILL = "idealised:zero_latency_next_print"  # IC-36
RANGE_ROWS = 5


def file_days(config, market, drop_after_close):
    """[(date, [(minute, Row), ...]), ...]: the days with at least one row from
    history_start to the last date, 09:30 to 15:59 (IC-40)."""
    days = []
    for date in sorted(market.rows):
        if not config.history_start <= date <= config.last:
            continue
        end = market.close_of.get(date) if drop_after_close else None
        rows = [(m, row) for m, row in sorted(market.rows[date].items())
                if end is None or m < end]
        if rows:
            days.append((date, rows))
    return days


def run_notebook(config, market):
    book = _Notebook(config)
    days = file_days(config, market, config.fixed["bars_after_early_close"] == "removed")
    table, trades = {}, []
    aum = book.A_0
    for position, (date, rows) in enumerate(days):
        if position == 0:
            # The first day is not in the loop (INTERFACE §3.1).
            table[date] = _row(date, "first", aum=aum)
            continue
        record, trade = book.day(date, rows, aum)
        aum = record["aum"]  # the double itself, also when it is not a number
        table[date] = {key: number(value) if isinstance(value, float) else value
                       for key, value in record.items()}
        if trade is not None:
            trades.append(trade)
    dates = [date for date in market.dates
             if config.history_start <= date <= config.last]
    sessions = [table.get(date) or _row(date, "absent") for date in dates]
    return {"sessions": sessions, "trades": trades, "decisions": [], "orders": [],
            "cell": None}


def _row(date, kind, **figures):
    row = {"date": date, "A": None, "net": None, "ret": None, "aum": None,
           "flags": [], "direction": None, "stop_ratio": None, "row": kind}
    row.update(figures)
    return row


class _Notebook(object):
    def __init__(self, config):
        fixed = config.fixed
        self.A_0 = float(config.A_0)
        self.risk = float(fixed["risk_fraction"])
        self.cap = float(fixed["cap"])
        self.commission = float(fixed["commission_per_share"])
        self.target_R = config.target_R  # infinity: no target (IC-06)
        self.strict_target = fixed["target_test"] == "strictly through"

    def day(self, date, rows, previous):
        """One processed day: its row and its trade, or None."""
        record = _row(date, "processed", A=previous, net=0.0, ret=0.0, aum=previous)
        read = rows[:RANGE_ROWS + 1]  # IC-76: read together, trade or not
        if len(rows) <= RANGE_ROWS:   # IC-05
            return self._finish(record, read), None
        first = [_prices(row) for _, row in rows[:RANGE_ROWS]]
        move = first[-1][3] - first[0][0]   # IC-43
        side = (move > 0) - (move < 0)
        record["direction"] = side
        if side == 0:
            return self._finish(record, read), None
        entry_minute, entry_row = rows[RANGE_ROWS]
        entry = double(entry_row.o)
        level = min(p[2] for p in first) if side == 1 else max(p[1] for p in first)
        stop = abs(divide(level, entry) - 1)
        record["stop_ratio"] = number(stop)
        shares = self._shares(previous, entry, stop)
        if shares == 0:  # IC-45: the notebooks test for zero and nothing else
            return self._finish(record, read), None
        trade = Trade(date, side, shares, entry_minute, entry, entry, FILL)
        # The levels are rebuilt from the ratio, in this order (§1.3, IC-44).
        if side == 1:
            trade.stop = entry * (1 - stop)
            target = entry * (1 + self.target_R * stop)
        else:
            trade.stop = entry * (1 + stop)
            target = entry * (1 - self.target_R * stop)
        trade.target = target if math.isfinite(target) else None
        read = rows[:self._scan(trade, rows, target)]
        change = trade.exit_ref - entry if side == 1 else entry - trade.exit_ref
        net = shares * change - shares * self.commission * 2   # IC-05
        record.update(net=net, ret=divide(net, previous), aum=previous + net)
        written = trade.as_dict(self.commission, None, True)
        written["net"] = number(net)  # the notebook's own figure
        return self._finish(record, read, trade.flags), written

    def _shares(self, equity, entry, stop):
        """IC-04: floor(min(A·0.01 / (entry·stop), 4·A / entry))."""
        if stop == 0:
            return 0
        size = min(divide(equity * self.risk, entry * stop),
                   divide(self.cap * equity, entry))
        # IC-69: no trade when the size is not a finite number.
        return math.floor(size) if math.isfinite(size) else 0

    def _scan(self, trade, rows, target):
        """From the sixth row: stop on touch, tie to the stop, a gap at the
        bar's open, else the last row's close.  Returns the rows read."""
        side, stop = trade.side, trade.stop
        for i in range(RANGE_ROWS, len(rows)):
            minute, row = rows[i]
            o, h, l, _ = _prices(row)
            stopped = l <= stop if side == 1 else h >= stop
            reached = self._reached(side, target, h, l)
            if stopped:
                gapped = o < stop if side == 1 else o > stop
                ref = o if gapped else stop
                if reached:
                    trade.flags.add("ambiguous_bar")  # IC-46
                trade.close(minute, ref, ref, FILL, "stop",
                            "gap_open" if gapped else "resting_level")
                return i + 1
            if reached:
                gapped = o > target if side == 1 else o < target
                ref = o if gapped else target
                trade.close(minute, ref, ref, FILL, "target")
                return i + 1
        # On a day of exactly six rows this is the entry's own row, as coded (IC-83).
        minute, row = rows[-1]
        close = double(row.c)
        trade.close(minute, close, close, FILL, "scheduled")
        return len(rows)

    def _reached(self, side, target, high, low):
        if self.strict_target:                                  # 2025
            return high > target if side == 1 else low < target
        return high >= target if side == 1 else low <= target   # 2026

    @staticmethod
    def _finish(record, read, trade_flags=()):
        """The session's flags: those of its trade (IC-46), and a recovered bar
        among the rows it read (IC-09, IC-10)."""
        flags = set(trade_flags)
        if any(row.recovered for _, row in read):
            flags.add("recovered_second_source")
        record["flags"] = sorted(flags)
        return record


def _prices(row):
    return double(row.o), double(row.h), double(row.l), double(row.c)
