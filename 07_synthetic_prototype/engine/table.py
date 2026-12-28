"""Calendar and canonical bar layer.

Bars are stored as delivered, beside a table of missing minutes and their classes.
Nothing is forward-filled. The class of a gap is given, never inferred.

Reads are logged: inside `ledger.decision(...)` every bar a rule touches becomes an
input row of the event ledger. Reads outside such a block, which price a fill or an exit
after the decision, leave no row.
"""
from collections import namedtuple
from functools import lru_cache

from .common import OPEN, VERIFIED, dec, t2m, ts

Bar = namedtuple("Bar", "o h l c v recovered")
RAW_LO, RAW_HI = OPEN, 15 * 60 + 59
t2m = lru_cache(maxsize=4096)(t2m)


@lru_cache(maxsize=200000)
def parse(o, h, l, c, v, recovered):
    """(bar, usable as delivered, close inside the bar's range). IC-07."""
    if not isinstance(v, int) or v <= 0:
        raise ValueError("volume must be a whole number above zero: %r" % (v,))
    b = Bar(dec(o), dec(h), dec(l), dec(c), v, recovered)
    good = not any(p is None or p <= 0 for p in b[:4])
    return b, good, good and b.l <= b.c <= b.h


class Table:
    def __init__(self, data, strategy, ledger):
        self.strategy, self.led = strategy, ledger
        self.cal = [d for d, _ in data["calendar"]]
        self.close = {d: t2m(x) for d, x in data["calendar"]}
        self.idx = {d: i for i, d in enumerate(self.cal)}
        self.halts = {}
        for h in data["halts"]:
            self.halts.setdefault(h["date"], []).append(
                (ts(h["start"]), None if h["end"] is None else ts(h["end"])))
        for v in self.halts.values():
            v.sort(key=lambda x: (x[0], x[1] is None, x[1] or 0))
        self.ssr = data["ssr"]
        self.dividends = {x["ex_date"]: x["amount"] for x in data["dividends"]}
        if len(self.dividends) != len(data["dividends"]):       # IC-87
            raise ValueError("two dividend records for one date")
        self.log = []
        self._bars, self._raw = {}, {}
        self._gap = {}
        for d, t, k in data["gaps"]:
            self._gap[d, t2m(t)] = k
        self._load(data)

    # ---- loading ---------------------------------------------------------
    def _regular(self, d, m):
        return d in self.close and OPEN <= m < self.close[d]

    def _load(self, data):
        second = self._second(data["second"])
        for d, t, o, h, l, c, v in data["primary"]:
            m = t2m(t)
            b, good, inside = parse(o, h, l, c, v, False)
            if RAW_LO <= m <= RAW_HI:
                self._raw.setdefault(d, {})[m] = (b, (o, h, l, c, v))
            if self._regular(d, m):
                if self._usable(good, inside, m):
                    self._bars.setdefault(d, {})[m] = b
                    s = second.get((d, m))
                    if self._can_recover and s and s[:4] != b[:4]:
                        self._note(d, m, "second_source_differs")
                else:                                   # IC-07: counts as missing
                    self._gap[d, m] = "G-data"
        self._recover(second)

    def _second(self, s):
        out, self._unsound = {}, []
        self._can_recover = bool(s and not s["adjusted"] and s["convention_proof"])
        for d, t, o, h, l, c, v in (s["rows"] if s else ()):
            m = t2m(t)
            b, good, inside = parse(o, h, l, c, v, True)
            if not self._regular(d, m):
                continue
            if not (good and inside and self.open_ok(b)):                       # IC-92
                self._unsound.append((d, m))
                continue
            out[d, m] = b
            self._raw_text = getattr(self, "_raw_text", {})
            self._raw_text[d, m] = (o, h, l, c, v)
        return out

    def _usable(self, good, inside, m):
        """IC-07. Strategy A: finite and above zero. Strategy B: the close must lie in
        the bar's range; bar 09:30 is dealt with in open_ok() and close_ok()."""
        return good and (self.strategy == "A" or inside or m == OPEN)

    def open_ok(self, b):
        return b.l <= b.o <= b.h

    def close_ok(self, b):
        return self.strategy == "A" or b.l <= b.c <= b.h

    def _recover(self, second):
        """VAL 8.5 step 1: every G-data or unclassed gap, before any strategy run."""
        if not self._can_recover:                       # IC-63: not used at all
            return
        for d, m in self._unsound:                      # recovers nothing, but is evidence
            if m not in self._bars.get(d, {}) and self.halt_over(d, m) is None and \
                    self.gap_class(d, m) == "G-notrade":
                self._note(d, m, "notrade_contradicted")
                self._gap[d, m] = "G-data"
        for (d, m), s in second.items():
            if self.halt_over(d, m) is not None:        # IC-64: the record governs
                self._note(d, m, "halt_second_source_bar")
                continue
            have = self._bars.get(d, {}).get(m)
            if have is not None:
                if not (self.strategy == "B" and m == OPEN and
                        not (self.open_ok(have) and self.close_ok(have))):
                    continue
            else:
                if self.gap_class(d, m) == "G-notrade":  # contradicted by the evidence
                    self._note(d, m, "notrade_contradicted")
            self._bars.setdefault(d, {})[m] = s
            self._gap.pop((d, m), None)
            self._raw.setdefault(d, {})[m] = (s, self._raw_text[d, m])

    def _note(self, d, m, kind):
        self.log.append({"date": d, "minute": m, "kind": kind})

    def missing(self):
        """Every missing regular minute, with the class it was given or none (VAL 3,
        "no silent fallback"). Part of the log of a run made with ledger=True."""
        return [{"date": d, "minute": m, "kind": "missing_bar",
                 "gap_class": self.gap_class(d, m)}
                for d in self.cal for m in range(OPEN, self.close[d])
                if m not in self._bars.get(d, {})]

    # ---- reading ---------------------------------------------------------
    def last(self, d):
        return self.close[d] - 1

    def bar(self, d, m):
        """The bar, or None when it is missing. Logged when a decision asks."""
        b = self._bars.get(d, {}).get(m)
        self.led.read(d, m, b, self)
        return b

    def gap_class(self, d, m):
        """Class of a missing minute: G-halt, G-notrade, G-data, or None."""
        k = self._gap.get((d, m))
        if k == "G-halt" and self.halt_over(d, m) is None:
            return "G-data"                             # IC-19
        return k

    def halt_over(self, d, m):
        """The halt record that covers the whole minute, or None. Of two that do, the
        one that ends later: trading resumes only after both (IC-84)."""
        found = [(a, b) for a, b in self.halts.get(d, ())
                 if a <= m * 60 and (b is None or b >= (m + 1) * 60)]
        return max(found, key=lambda h: (h[1] is None, h[1] or 0)) if found else None

    def evidence(self, d, m):
        """Where the class of a missing minute comes from (VAL 3, assertion 10)."""
        k = self.gap_class(d, m)
        if k == "G-halt":
            return "halt record from %d s" % self.halt_over(d, m)[0]
        return "gap table" if k is not None else "no class given"

    def known_halt(self, d, decision_ts, feed):
        """IC-17: the notice has arrived and the halt is in force at the decision."""
        for a, b in self.halts.get(d, ()):
            self.led.other(d, "halt_notice", a + feed)
            if a + feed <= decision_ts and a <= decision_ts and (
                    b is None or decision_ts < b):
                return True
        return False

    def next_bar(self, d, m):
        """IC-21, IC-18: the next bar after missing minute m, by its class.

        Returns (minute, None), or (None, "none") when the session holds no such bar,
        or (None, "G-data") when a data gap comes first."""
        after = None
        if self.gap_class(d, m) == "G-halt":
            after = self.halt_over(d, m)[1]
            if after is None:                           # no resumption: no bar qualifies,
                after = 24 * 3600                       # a data gap still counts (IC-21)
        for x in range(m + 1, self.last(d) + 1):
            if self.bar(d, x) is not None:
                if after is None or (x + 1) * 60 > after:
                    return x, None
            elif self.gap_class(d, x) not in VERIFIED:
                return None, "G-data"
        return None, "none"

    def latest_bar(self, d, m):
        """The latest bar before missing minute m, if every minute between has a
        verified class (SPEC 2.6, IC-28). Otherwise None."""
        x = m
        while x >= OPEN:
            b = self.bar(d, x)
            if b is not None:
                return x
            if self.gap_class(d, x) not in VERIFIED:
                return None
            x -= 1
        return None

    def short_restricted(self, d, decision_ts, feed):
        """SPEC 2.3: carried over, or triggered early enough to be known."""
        for r in self.ssr:
            if r["date"] == d:
                if r.get("carried"):
                    return True
                self.led.other(d, "short_restriction", ts(r["time"]) + feed)
                if ts(r["time"]) + feed <= decision_ts:
                    return True
        return False

    def raw_day(self, d):
        """Rows 09:30 to 15:59 as the vendor delivered them, after recovery."""
        return self._raw.get(d, {})

    def raw_dates(self):
        return sorted(self._raw)
