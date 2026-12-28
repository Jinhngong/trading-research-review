"""Synthetic data for the tests.  Every date is in 2099; nothing is real."""

import datetime

from independent import run


def hhmm(m):
    return "%02d:%02d" % (m // 60, m % 60)


def mins(text):
    h, m = text.split(":")
    return int(h) * 60 + int(m)


def weekdays(n, start="2099-01-05"):
    day = datetime.date.fromisoformat(start)
    out = []
    while len(out) < n:
        if day.weekday() < 5:
            out.append(day.isoformat())
        day += datetime.timedelta(days=1)
    return out


class Data(object):
    """A flat market at `base`, changed bar by bar."""

    def __init__(self, dates, base="100", closes=None):
        self.closes = {d: (closes or {}).get(d, "16:00") for d in dates}
        self.dates = list(dates)
        self.bars = {d: {m: [base] * 4 + [1000]
                         for m in range(570, mins(self.closes[d]))} for d in dates}
        self.second = None
        self.gaps, self.halts, self.dividends, self.ssr = [], [], [], []

    def bar(self, date, time, o, h, l, c, v=1000):
        self.bars[date][mins(time)] = [str(o), str(h), str(l), str(c), v]
        return self

    def flat(self, date, start, end, price):
        """Bars start..end (inclusive) all at one price."""
        for m in range(mins(start), mins(end) + 1):
            self.bars[date][m] = [str(price)] * 4 + [1000]
        return self

    def drop(self, date, start, end=None, name=None):
        """Remove bars start..end and state their class."""
        for m in range(mins(start), mins(end or start) + 1):
            self.bars[date].pop(m, None)
            if name:
                self.gaps.append([date, hhmm(m), name])
        return self

    def halt(self, date, start, end):
        self.halts.append({"date": date, "start": start, "end": end})
        return self

    def recover(self, date, time, o, h, l, c, adjusted=False, proof=True, v=1000):
        if self.second is None:
            self.second = {"adjusted": adjusted, "convention_proof": proof, "rows": []}
        self.second["rows"].append([date, time, str(o), str(h), str(l), str(c), v])
        return self

    def build(self):
        return {"calendar": [[d, self.closes[d]] for d in self.dates],
                "primary": [[d, hhmm(m)] + self.bars[d][m]
                            for d in sorted(self.bars) for m in sorted(self.bars[d])],
                "second": self.second, "gaps": self.gaps, "halts": self.halts,
                "dividends": self.dividends, "ssr": self.ssr}


def spec(spec_id, dates, first=None, last=None, **changes):
    """A run with neutral declarations; keyword arguments replace keys."""
    run = {"spec_id": spec_id, "overrides": {}, "history_start": dates[0],
           "first": first or dates[0], "last": last or dates[-1], "entry_level": None,
           "delays": None, "lambda_stop": None, "cost": None, "margin": None}
    if "-exec" in spec_id:
        run.update(entry_level="E1",
                   delays={"feed": "1", "wait": "0.5", "proc": "0.25", "tx": "0.25"},
                   cost={"scenario": "Gross"},
                   margin={"scenario": "M-maint-ref"})
        if spec_id.startswith("A"):
            run["lambda_stop"] = "0.5"
    run.update(changes)
    return run


def run_tested(built, the_spec, test_inputs=None):
    """run() with test inputs beside the run (IC-89).  The field of the run that
    a cap or a cost replaces is emptied."""
    the_spec = dict(the_spec)
    if "cap" in (test_inputs or {}):
        the_spec["margin"] = None
    if "cost" in (test_inputs or {}):
        the_spec["cost"] = None
    return run(built, the_spec, test_inputs=test_inputs)
