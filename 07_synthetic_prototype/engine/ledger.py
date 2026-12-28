"""Event ledger (ARCH section 6). Input rows are written by the table, not by rules.

Row kinds: input (a bar a decision read), notice (a halt or restriction it looked at),
window (the sources of a band or volatility window, and of the previous close), order,
fill (both legs of every trade), gap (a missing minute met while a position was open or
at its scheduled exit) and session. Reads made after the decision, to price an exit, are
not inputs and leave no input row. A row about a missing bar carries its class, where it
fell and the evidence for the class. Notebook and code files take no timed decision and write no ledger.
"""
from contextlib import contextmanager


class Ledger:
    def __init__(self, on, feed=0):
        self.on, self.feed = on, feed
        self.rows, self._seq, self._ctx, self._where = [], 0, None, None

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

    @contextmanager
    def where(self, context):
        """The gap_context of the bars read inside this block (ARCH 6)."""
        old, self._where = self._where, context
        try:
            yield
        finally:
            self._where = old

    @staticmethod
    def _missing(tab, d, m, context):
        return {"gap_class": tab.gap_class(d, m) or "none", "gap_context": context,
                "evidence": tab.evidence(d, m)}

    def gap(self, tab, d, m, context):
        if self.on:
            self._add(row="gap", session=d, bar_date=d, bar_start_ts=m * 60,
                      **self._missing(tab, d, m, context))

    def read(self, d, m, bar, tab):
        if not self.on or self._ctx is None:
            return
        date, name, dts = self._ctx
        gap = (dict.fromkeys(("gap_class", "gap_context", "evidence")) if bar is not None
               else self._missing(tab, d, m, self._where))
        self._add(row="input", session=date, decision=name, decision_ts=dts,
                  bar_date=d, bar_start_ts=m * 60, bar_end_ts=(m + 1) * 60,
                  data_available_ts=(m + 1) * 60 + self.feed,
                  present=bar is not None, **gap)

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
