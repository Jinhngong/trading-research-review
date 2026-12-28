"""What one session leaves behind, and how it is written (INTERFACE §3)."""

import math
from decimal import Decimal
from fractions import Fraction

from .timeutil import bar_name

# The two states of F-B4 that a cell counts (SPEC §4.2, IC-90).
BAND_VWAP = ("above_band_below_vwap", "below_band_above_vwap")


def number(value):
    """Any exact or double figure -> an ordinary JSON number, or None."""
    if value is None or isinstance(value, (int, str)):
        return value
    if isinstance(value, (Fraction, Decimal)):
        return float(value)
    return value if value == value and abs(value) != float("inf") else None


def divide(a, b):
    """IEEE division of doubles, as the sources' libraries do it: a zero
    divisor gives an infinity or a missing value, never an error."""
    if b == 0:
        return float("nan") if a == 0 or a != a else math.copysign(float("inf"), a)
    return a / b


class Trade(object):
    """One position.  Exit fields stay None while it is open (IC-37)."""

    def __init__(self, date, side, shares, entry_minute, entry_ref, entry_price,
                 entry_class):
        self.date = date
        self.side = side
        self.shares = shares
        self.entry_minute = entry_minute
        self.entry_ref = entry_ref
        self.entry_price = entry_price
        self.entry_class = entry_class
        self.stop = None
        self.target = None
        self.exit_minute = None
        self.exit_ref = None
        self.exit_price = None
        self.exit_class = None
        self.exit_type = None
        self.stop_exit_ref = None
        self.adv_exit_ref = None
        self.adv_exit_price = None
        # -exec files only (IC-90): the volumes of the two bars whose prices are
        # used, and Strategy A's modelled loss per share at the stop.
        self.entry_volume = None
        self.exit_volume = None
        self.risk_at_stop = None
        self.flags = set()

    def close(self, minute, ref, price, fill_class, exit_type, stop_exit_ref=None,
              volume=None):
        self.exit_minute = minute
        self.exit_ref = ref
        self.exit_price = price
        self.exit_class = fill_class
        self.exit_type = exit_type
        self.stop_exit_ref = stop_exit_ref
        self.exit_volume = volume

    def _participation(self, volume):
        """§2.3, IC-90: reported afterwards; nothing reads it."""
        return None if volume is None or self.shares is None else (
            Fraction(self.shares, volume))

    def result_at(self, exit_price, commission):
        """§5.2: d·(P_out − P_in) less the commission of both orders."""
        if exit_price is None:
            return None
        return self.side * (exit_price - self.entry_price) - 2 * commission

    def net(self, commission):
        result = self.result_at(self.exit_price, commission)
        return None if result is None or self.shares is None else self.shares * result

    def as_dict(self, commission, equity, priced, risk_fraction=None):
        """`risk_fraction`: given for a Strategy A paper or -exec trade, which
        has R fields."""
        with_r = risk_fraction is not None
        result = self.result_at(self.exit_price, commission)
        net = self.net(commission) if priced else None
        r_real = self.side * (self.entry_ref - self.stop) if with_r else None
        r_stop = r_budget = None
        if with_r and result is not None and r_real > 0:
            r_stop = result / r_real           # §1.5
        if with_r and net is not None:
            # §1.5: net / (0.01·A); the 1% is `risk_fraction` (IC-94).
            r_budget = net / (risk_fraction * equity)
        account_risk = None
        if None not in (self.risk_at_stop, self.shares, equity):
            # §2.3, IC-90: formed at the entry, so also without a priced exit.
            account_risk = self.shares * self.risk_at_stop / equity
        adv = self.result_at(self.adv_exit_price, commission)
        return {
            "date": self.date, "side": self.side, "shares": self.shares,
            "entry_bar": bar_name(self.entry_minute),
            "entry_ref": number(self.entry_ref),
            "entry_price": number(self.entry_price),
            "entry_class": self.entry_class,
            "stop": number(self.stop), "target": number(self.target),
            "exit_bar": bar_name(self.exit_minute),
            "exit_ref": number(self.exit_ref),
            "exit_price": number(self.exit_price),
            "exit_class": self.exit_class, "exit_type": self.exit_type,
            "stop_exit_ref": self.stop_exit_ref,
            "result_per_share": number(result), "net": number(net),
            "R_real": number(r_real), "R_budget": number(r_budget),
            "R_stop": number(r_stop),
            "adv_exit_ref": number(self.adv_exit_ref),
            "adv_exit_price": number(self.adv_exit_price),
            "adv_net": number(self.shares * adv if net is not None and adv is not None
                              else None),
            "account_risk": number(account_risk),
            "entry_participation": number(self._participation(self.entry_volume)),
            "exit_participation": number(self._participation(self.exit_volume)),
            "flags": sorted(self.flags),
        }


class Outcome(object):
    """The result of one session of a paper or -exec file, before equity."""

    def __init__(self):
        self.flags = set()
        self.contexts = set()
        self.unpriced = False     # no recorded return, for a reason of its own
        self.warmup = False
        self.trades = []
        self.decisions = []
        self.orders = []
        self.extra = {}           # the strategy's own session fields
        self.band_vwap = []       # one name of BAND_VWAP for each such decision

    def read(self, bar):
        """A rule of this session read `bar` (IC-10)."""
        if bar is not None and bar.recovered:
            self.flags.add("recovered_second_source")

    def stop(self, flag, *contexts):
        """Modelling stops at something unknown (IC-37)."""
        self.unpriced = True
        self.flags.add(flag)
        self.contexts.update(contexts)

    def all_flags(self):
        """Session flags, with those of its trades and decisions."""
        flags = set(self.flags)
        for trade in self.trades:
            flags |= trade.flags
        for decision in self.decisions:
            flags.update(decision["flags"])
        return flags
