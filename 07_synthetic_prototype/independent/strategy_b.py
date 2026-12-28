"""Strategy B, paper and -exec files: one session (SPEC §4.1 to §4.9).

The order of the tests before the first decision is IC-14 and at one decision
IC-15."""

from collections import namedtuple
from fractions import Fraction
from math import isqrt

from .orders import price_closing, price_opening, scheduled_exit
from .record import BAND_VWAP, Outcome, Trade, number
from .timeutil import OPEN_MIN, bar_name, stamp
from .windows import INSUFFICIENT, Windows, square_root

SAME_PRINT = "idealised:same_print_as_decision"
NEXT_PRINT = "idealised:zero_latency_next_print"
PROXY = "next_bar_open_proxy"
CONDITIONAL = "conditional_bar_scenario"

FIRST_DECISION, LAST_DECISION, STEP = 10 * 60, 15 * 60 + 30, 30

# The previous close as session t reads it.  kind as in windows.PrevClose.
Previous = namedtuple("Previous", "kind status raw adjusted recovered")


def decision_times(close):
    """10:00, 10:30, ... 15:30; on an early close, up to the last half-hour at
    least one bar before the calendar close (F-B7)."""
    return [tau for tau in range(FIRST_DECISION, LAST_DECISION + 1, STEP)
            if tau + 1 <= close]


# -- position rules (§4.2).  Each returns the position the rule wants. ------

def rule_b0(position, p, upper, lower, vwap):
    if p > upper:
        return 1
    if p < lower:
        return -1
    return position


def rule_b1_code(position, p, upper, lower, vwap):
    if p > upper and p > vwap:
        return 1
    if p < lower and p < vwap:
        return -1
    return 0


def rule_b1_paper(position, p, upper, lower, vwap):
    """The entry tests the band only, so a price exactly on VWAP enters (IC-71)."""
    closed = 0
    if position == 1 and p < max(upper, vwap):
        position, closed = 0, 1
    elif position == -1 and p > min(lower, vwap):
        position, closed = 0, -1
    if position == 0:  # F-B4: no re-entry in the direction just closed
        if p > upper and closed != 1:
            return 1
        if p < lower and closed != -1:
            return -1
    return position


RULES = {"B0": rule_b0, "B1-code": rule_b1_code, "B1-paper": rule_b1_paper}

_ACTIONS = {(0, 0): "none", (0, 1): "open_long", (0, -1): "open_short",
            (1, 0): "close", (-1, 0): "close",
            (1, -1): "reverse_to_short", (-1, 1): "reverse_to_long"}


def action_name(before, wanted):
    return "none" if before == wanted else _ACTIONS[(before, wanted)]


class StrategyB(object):
    r_unit = None  # no R fields

    def __init__(self, config, market):
        fixed = config.fixed
        self.config = config
        self.market = market
        self.costs = config.costs
        self.settings = config.settings
        self.windows = Windows(
            market, config.history_start, config.settings["pc_rule"],
            config.settings["window_rule"], fixed["window"],
            fixed.get("vol_returns"), fixed.get("vol_divisor"))  # B2 files only
        self.rule = RULES[fixed["position_rule"]]
        self.reads_vwap = fixed["position_rule"] != "B0"
        self.counts_band_vwap = fixed["position_rule"] == "B1-paper"  # F-B4, IC-90
        self.adjusts = fixed["previous_close"] != "raw"
        self.vol_target = (Fraction(fixed["vol_target"]) if "vol_target" in fixed
                           else None)
        if self.vol_target is None:
            self.caps = None  # IC-31: no cap in B0 and B1
        elif config.is_exec:
            self.caps = config.caps
        else:
            self.caps = {1: Fraction(fixed["cap"]), -1: Fraction(fixed["cap"])}

    def run_session(self, index, equity):
        """`equity` is A, or None when equity_status is unknown."""
        session = self.market.session(index)
        out = Outcome()
        times = decision_times(session.close)
        bands = {tau: self.windows.band(index, tau - 1) for tau in times}
        vol = self.windows.volatility(index) if self.vol_target is not None else None
        previous = self._previous_close(index, session.date)
        first = session.day_open_bar()
        out.extra = self._session_fields(first, previous, vol)
        if (any(band.status == INSUFFICIENT for band in bands.values())
                or (vol is not None and vol.status == INSUFFICIENT)):
            out.warmup = True  # IC-14 test 1: no flag
            return out
        self._session_reads(out, first, previous, vol)
        if self._settled_before_decisions(session, out, first, previous, vol):
            return out
        shares = self._share_counts(equity, first.o, vol)
        day = _Day(self, session, out, first.o, previous.adjusted, bands, shares)
        day.run(times)
        if vol is not None and vol.status == "unresolved" and out.trades:
            out.stop("data_quality_unresolved", "vol_window")  # §4.9
        return out

    # -- session inputs ----------------------------------------------------

    def _previous_close(self, index, date):
        held = self.windows.previous_close(index)
        if held is None:
            return Previous("unknown", None, None, None, False)
        if held.kind != "value" or not self.adjusts:
            return Previous(held.kind, held.status, held.raw, held.raw, held.recovered)
        amount, known = self.market.dividend(date)
        if not known:
            # IC-60: the status is undefined, PC is null and PC_raw keeps its value.
            return Previous("unknown", "undefined", held.raw, None, held.recovered)
        return Previous("value", held.status, held.raw, held.raw - amount, held.recovered)

    @staticmethod
    def _session_fields(first, previous, vol):
        complete = vol is not None and vol.status == "complete"
        return {
            "Oday": number(first.o) if first is not None else None,
            "pc_status": previous.status,
            "PC_raw": number(previous.raw), "PC": number(previous.adjusted),
            "vol_window_status": vol.status if vol is not None else None,
            "sigma_d": number(square_root(vol.variance)) if complete else None,
            "vol_dates": vol.dates if complete else None,
        }

    @staticmethod
    def _session_reads(out, first, previous, vol):
        """Flags of the inputs every non-warm-up session reads (IC-10)."""
        out.read(first)
        if previous.status == "carried":  # IC-51: also in a settled session
            out.flags.add("pc_carried")
        # IC-76: read together; a window that was not formed used no observation.
        if previous.recovered or (vol is not None and vol.recovered):
            out.flags.add("recovered_second_source")

    def _settled_before_decisions(self, session, out, first, previous, vol):
        """IC-14 tests 2 and 3.  True when the session has no decision."""
        by_cause = self.settings["opening_gap_record"] == "by_cause"
        facts = set()
        if vol is not None and vol.status == "undefined_market_fact":
            facts.add("no_trade_vol_undefined")       # F-B5
        if previous.kind == "market":
            facts.add("no_trade_pc_undefined")        # §4.8 case 5, or strict
        if by_cause and session.day_open_verified_absent():
            facts.add("no_trade_opening_verified")    # §2.7
        if facts:
            out.flags |= facts
            return True
        unknown = []
        if previous.kind == "unknown":
            unknown.append("previous_close")
        if first is None:
            unknown.append("opening_input")           # IC-16 under unpriced_any
        if unknown:
            out.stop("data_quality_unresolved", *unknown)
        return bool(unknown)

    def _share_counts(self, equity, day_open, vol):
        """§4.3, §4.6: one count for each side, fixed for the day.  None when
        A or σd is unknown."""
        if equity is None or (vol is not None and vol.status == "unresolved"):
            return {1: None, -1: None}
        if vol is None:
            count = _floor(equity / day_open)
            return {1: count, -1: count}
        return {side: self._leveraged(equity, day_open, vol.variance, cap)
                for side, cap in self.caps.items()}

    def _leveraged(self, equity, day_open, variance, cap):
        """floor(A · min(cap, 0.02/σd) / Oday), without rounding σd.

        0.02/σd < cap exactly when 0.02² < cap²·σd².  The floor of a positive
        square root is the integer root of the floor of its square, so no digit
        of σd is lost (IC-01 asks for 40)."""
        if equity <= 0 or cap ** 2 * variance <= self.vol_target ** 2:
            return _floor(equity * cap / day_open)
        square = (equity * self.vol_target / day_open) ** 2 / variance
        return isqrt(_floor(square))


def _floor(value):
    value = Fraction(value)
    return value.numerator // value.denominator


class _Day(object):
    """The decisions of one session, in time order (IC-14 test 4)."""

    def __init__(self, strategy, session, out, day_open, previous, bands, shares):
        self.strategy = strategy
        self.config = strategy.config
        self.costs = strategy.costs
        self.session = session
        self.out = out
        self.upper_base = max(day_open, previous)
        self.lower_base = min(day_open, previous)
        self.bands = bands
        self.shares = shares
        self.position = 0
        self.trade = None        # the trade open once every sent order is filled
        self.pending = []        # (fill minute, position after it), in order
        self.working_to_close = False
        self.next_vwap = OPEN_MIN
        self.price_volume = Fraction(0)
        self.volume = 0

    def run(self, times):
        for tau in times:
            self._decision(tau)
            if self.out.unpriced:
                return  # IC-37: modelling has stopped
        if self.trade is not None:
            self._final_exit()

    # -- inputs of one decision --------------------------------------------

    def _add_vwap(self, last):
        """Add the bars up to `last`.  Returns False when a minute before it is
        not known (§2.6, "any other bar"); the caller tests `last` itself."""
        complete = True
        for m in range(self.next_vwap, last + 1):
            bar = self.session.usable_bar(m)
            if bar is not None:
                self.out.read(bar)
                self.price_volume += (bar.h + bar.l + bar.c) * bar.v
                self.volume += bar.v
            elif self.session.usable_class(m) not in ("G-halt", "G-notrade"):
                complete = complete and m == last
        self.next_vwap = last + 1
        return complete

    def _decision(self, tau):
        """One decision: IC-15, §4.2, §4.5, IC-26."""
        self._apply_fills(tau)
        last = tau - 1  # the decision bar
        band = self.bands[tau]
        record = {
            "date": self.session.date, "tau": bar_name(tau), "p": None, "sigma": None,
            "UB": None, "LB": None, "vwap": None,
            "band_window_status": band.status, "window_dates": band.dates,
            "passed_over": band.passed_over, "position_before": self.position,
            "action": "unresolved", "flags": []}
        self.out.decisions.append(record)
        unknown, flags = [], set()
        state, at, bar = self.session.last_traded(last)
        if state == "bar":
            self.out.read(bar)
            if at != last:
                flags.add("decision_price_carried")
        else:
            unknown.append("decision_bar")
        # IC-57: a G-data decision bar is listed as `decision_bar` alone.
        if self.strategy.reads_vwap and not self._add_vwap(last):
            unknown.append("vwap_input")
        if band.status == "unresolved":
            unknown.append("band_window")
        # IC-76: the decision bar, the VWAP bars and the window are read together,
        # also when one of them leaves the decision unresolved.
        if band.recovered:
            self.out.flags.add("recovered_second_source")
        if unknown:
            # IC-59: also while an earlier order is still working.  IC-58: the
            # decision was not taken, so its prices are null and its flags empty.
            # IC-75: also where an order extended to the close makes a zero certain.
            self.out.stop("data_quality_unresolved", *unknown)
            return
        price = bar.c
        vwap = self.price_volume / (3 * self.volume) if self.strategy.reads_vwap else None
        upper = lower = None
        if band.sigma is not None:
            upper = self.upper_base * (1 + band.sigma)
            lower = self.lower_base * (1 - band.sigma)
        record.update(p=number(price), sigma=number(band.sigma), UB=number(upper),
                      LB=number(lower), vwap=number(vwap))
        if self.strategy.counts_band_vwap and upper is not None:
            self._count_band_vwap(price, upper, lower, vwap)
        wanted = self._wanted(price, upper, lower, vwap, flags)
        if wanted is None:
            record["action"] = "working"
        else:
            record["action"] = action_name(self.position, wanted)
            if wanted != self.position:
                self._send(tau, price, at == last, wanted, flags)
        record["flags"] = sorted(flags)

    def _count_band_vwap(self, price, upper, lower, vwap):
        """§4.2, IC-90: whatever the position, also while an order is working."""
        if upper < price < vwap:
            self.out.band_vwap.append(BAND_VWAP[0])
        elif vwap < price < lower:
            self.out.band_vwap.append(BAND_VWAP[1])

    def _wanted(self, price, upper, lower, vwap, flags):
        """The position the rule wants; None while an order is still working."""
        undefined = upper is None
        if undefined:
            flags.add("band_undefined_market_fact")
        if self.pending or self.working_to_close:
            # IC-78: nothing is closed or held, so neither of those flags is set.
            return None  # IC-26
        if not undefined:
            return self.strategy.rule(self.position, price, upper, lower, vwap)
        if self.position == 0:
            return 0
        if self.config.settings["strict_undefined_action"] == "hold":
            flags.add("held_band_undefined")
            return self.position
        flags.add("closed_band_undefined")
        self.trade.flags.add("closed_band_undefined")
        return 0

    def _apply_fills(self, tau):
        """A fill whose bar started before τ has changed the position (IC-26)."""
        while self.pending and self.pending[0][0] < tau:
            self.position = self.pending.pop(0)[1]

    # -- orders ------------------------------------------------------------

    def _reference_minute(self, tau):
        """§4.6; a paper file's fill reference is the decision bar itself."""
        if self.config.is_paper:
            return tau - 1
        return tau if self.config.entry_level == "E0" else tau + 1

    def _send(self, tau, price, bar_exists, wanted, flags):
        """One closing order, one opening order, or both, the closing one first
        (F-B6).  Each follows its own table of §2.5."""
        # IC-55: both leave at the same moment and both are recorded, each with
        # its own outcome.  Modelling stops after the two, never between them.
        if self.position != 0:
            self._close(tau, price, bar_exists)
        if wanted != 0:
            self._open(tau, price, bar_exists, wanted, flags)

    def _normal_class(self):
        if self.config.is_paper:
            return SAME_PRINT
        return NEXT_PRINT if self.config.entry_level == "E0" else PROXY

    def _close(self, tau, price, bar_exists):
        trade, side = self.trade, self.trade.side
        ref_minute = self._reference_minute(tau)
        if self.config.is_paper and bar_exists:
            minute, ref, fill_class = ref_minute, price, SAME_PRINT
            volume = None  # a paper file reports no participation (IC-90)
        else:
            # IC-77: when the search fails, modelling stops at this decision.
            fill = price_closing(self.session, ref_minute)
            fill_class = self._normal_class() if fill.kind == "normal" else CONDITIONAL
            self._order_row(tau, "close", side, trade.shares, fill, fill_class)
            if fill.outcome != "filled":
                self.out.stop(fill.flag, "fill_reference")
                return
            self.out.read(fill.bar)
            if fill.flag:
                trade.flags.add(fill.flag)
            minute, ref, volume = fill.minute, fill.ref, self._volume(fill.bar)
        trade.close(minute, ref, ref - side * self.costs.s_out, fill_class, "signal",
                    volume=volume)
        self.trade = None
        self.pending.append((minute, 0))

    def _open(self, tau, price, bar_exists, side, flags):
        shares = self.shares[side]
        if self._halt_blocks(tau, bar_exists):  # IC-56: before the share count
            flags.add("no_order_halt")
            return
        if shares is not None and shares <= 0:
            flags.add("no_order_zero_size")  # IC-33
            return
        ref_minute = self._reference_minute(tau)
        if self.config.is_paper and bar_exists:
            minute, ref, fill_class = ref_minute, price, SAME_PRINT
            volume = None
        else:
            settings = self.config.settings
            fill = price_opening(self.session, ref_minute, settings["lifetime_rule"],
                                 settings["notrade_record"])
            fill_class = PROXY if fill.extended else self._normal_class()  # IC-50
            self._order_row(tau, "open", side, shares, fill, fill_class)
            if fill.outcome != "filled":
                if fill.flag != "data_quality_unresolved":
                    flags.add(fill.flag)
                if fill.unpriced:
                    self.out.stop(fill.flag, "fill_reference")
                elif fill.lifetime_rule == "SG-nextbar":
                    self.working_to_close = True  # IC-54
                return
            self.out.read(fill.bar)
            minute, ref, volume = fill.minute, fill.ref, self._volume(fill.bar)
        if self.out.unpriced:
            return  # the closing half of the reversal found no price
        self.trade = Trade(self.session.date, side, shares, minute, ref,
                           ref + side * self.costs.s_in, fill_class)
        self.trade.entry_volume = volume
        self.out.trades.append(self.trade)
        self.pending.append((minute, side))

    def _volume(self, bar):
        """IC-90: participation is reported by an -exec file only."""
        return bar.v if self.config.is_exec else None

    def _halt_blocks(self, tau, bar_exists):
        """No opening order in a halt the strategy knows of (§2.5, IC-17)."""
        if self.config.is_paper:  # IC-20
            return not bar_exists and self.session.gap_class(tau - 1) == "G-halt"
        times = self._times(tau)
        return self.session.halt_known(times["decision"], self.config.delays["feed"])

    def _times(self, tau):
        delays = self.config.delays
        end = Fraction(tau * 60)
        available = end + delays["feed"]
        decision = available + delays["wait"]
        submit = decision + delays["proc"]
        return {"end": end, "available": available, "decision": decision,
                "submit": submit, "live": submit + delays["tx"]}

    def _order_row(self, tau, kind, side, shares, fill, fill_class):
        if not self.config.is_exec:
            return  # INTERFACE §3.4: -exec files only
        times = self._times(tau)
        filled = fill.outcome == "filled"
        opening = kind == "open"
        self.out.orders.append({
            "date": self.session.date, "kind": kind, "side": side, "shares": shares,
            "decision_bar_end_ts": stamp(times["end"]),
            "data_available_ts": stamp(times["available"]),
            "decision_ts": stamp(times["decision"]),
            "order_submit_ts": stamp(times["submit"]),
            "order_live_ts": stamp(times["live"]),
            "fill_ref_bar_start_ts": stamp(self._reference_minute(tau) * 60),
            "lifetime_rule": fill.lifetime_rule if opening else None,
            "entry_expiry_ts": stamp(fill.expiry) if opening else None,
            "outcome": fill.outcome, "gap_class": fill.gap_class,
            "fill_ts": stamp(fill.minute * 60) if filled else None,
            "ref_price": number(fill.ref),
            "fill_class": fill_class if filled else None,
        })

    # -- the scheduled exit --------------------------------------------------

    def _final_exit(self):
        """§2.6, IC-27 to IC-29."""
        exit_ = scheduled_exit(self.session)
        if exit_.kind is None:
            self.out.stop(exit_.flag, "scheduled_exit")
            return
        self.out.read(exit_.bar)
        trade = self.trade
        if exit_.kind == "carried":
            fill_class = CONDITIONAL
            trade.flags.add("scheduled_exit_carried")
        elif self.config.is_paper:
            fill_class = SAME_PRINT
        else:
            fill_class = "scheduled_close"
            trade.flags.add("scheduled_exit_approx")
        trade.close(exit_.minute, exit_.ref, exit_.ref - trade.side * self.costs.s_out,
                    fill_class, "scheduled", volume=self._volume(exit_.bar))
