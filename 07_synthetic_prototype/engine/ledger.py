"""Event ledger (ARCH section 6). Input rows are written by the table, not by rules.

Row kinds: input (a bar a decision read), notice (a halt or restriction it looked at),
window (the sources of a band or volatility window), order, fill (both legs of every
trade) and session. Reads made after the decision, to price an exit, are not inputs and
leave no row. Notebook and code files take no timed decision and write no ledger.
"""
from contextlib import contextmanager


class Ledger:
    def __init__(self, on, feed=0):
        self.on, self.feed = on, feed
        self.rows, self._seq, self._ctx = [], 0, None

    def _add(self, **row):
        self._seq += 1
        row["event_seq"] = self._seq
        self.rows.append(row)

    @contextmanager
    def decision(self, date, name, decision_ts):
        """Reads made inside this block are inputs of one decision."""
        old, self._ctx = self._ctx, (date, name, decision_ts)
        try:
            yield
        finally:
            self._ctx = old

    def read(self, d, m, bar):
        if not self.on or self._ctx is None:
            return
        date, name, dts = self._ctx
        self._add(row="input", session=date, decision=name, decision_ts=dts,
                  bar_date=d, bar_start_ts=m * 60, bar_end_ts=(m + 1) * 60,
                  data_available_ts=(m + 1) * 60 + self.feed,
                  present=bar is not None)

    def other(self, d, what, available):
        if not self.on or self._ctx is None:
            return
        date, name, dts = self._ctx
        self._add(row="notice", session=date, decision=name, decision_ts=dts,
                  bar_date=d, what=what, data_available_ts=available,
                  used=available <= dts)

    def order(self, **row):
        if self.on:
            self._add(row="order", **row)

    def window(self, **row):
        if self.on:
            self._add(row="window", **row)

    def fill(self, **row):
        if self.on:
            self._add(row="fill", **row)

    def session(self, **row):
        if self.on:
            self._add(row="session", **row)
