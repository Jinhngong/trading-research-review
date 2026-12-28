"""Strategy A, paper and -exec files: one session (SPEC §1.1, §2, §5.2).

The order of the tests is IC-12.  A paper file is the special case with the
fill reference in bar 09:35, P_ref = O[09:35], no order rows and no cost but
commission."""

from fractions import Fraction

from .orders import price_closing, price_opening, scheduled_exit
from .record import Outcome, Trade, number
from .timeutil import OPEN_MIN, seconds, stamp

RANGE_LAST = OPEN_MIN + 4   # bar 09:34
NEXT_BAR = OPEN_MIN + 5     # bar 09:35

IDEALISED = "idealised:zero_latency_next_print"
PROXY = "next_bar_open_proxy"
CONDITIONAL = "conditional_bar_scenario"

# Entry level -> (decision bar, fill-reference bar), SPEC §2.2.
LEVELS = {"E0": (RANGE_LAST, NEXT_BAR), "E1": (RANGE_LAST, NEXT_BAR + 1),
          "E2": (NEXT_BAR, NEXT_BAR + 2)}


class StrategyA(object):
    counts_band_vwap = False

    def __init__(self, config, market):
        fixed = config.fixed
        self.config = config
        self.market = market
        self.costs = config.costs
        self.risk = self.r_unit = Fraction(fixed["risk_fraction"])
        self.target_r = Fraction(fixed["target_R"])
        self.target_test = fixed["target_test"]
        if config.is_exec:
            self.caps = config.caps
            self.decision_bar, self.fill_ref = LEVELS[config.entry_level]
            self.tick = Fraction(fixed["tick"])
        else:
            self.caps = {1: Fraction(fixed["cap"]), -1: Fraction(fixed["cap"])}
            self.decision_bar, self.fill_ref = None, NEXT_BAR
            self.tick = None

    # -- one session -------------------------------------------------------

    def run_session(self, index, equity):
        """`equity` is A, or None when equity_status is unknown."""
        session = self.market.session(index)
        out = Outcome()
        out.extra = {"direction": None, "stop": None, "P_ref": None,
                     "R_plan": None, "size_rule": None}
        if not self._opening_bars_exist(session, out):          # test 1
            return out
        side, stop = self._direction_and_stop(session)
        out.extra["direction"] = side
        if side == 0:                                           # test 2
            return out
        ref_bar = session.bar(RANGE_LAST if self.config.is_exec else NEXT_BAR)
        p_ref = ref_bar.c if self.config.is_exec else ref_bar.o
        r_plan = side * (p_ref - stop)
        out.extra.update(stop=number(stop), P_ref=number(p_ref), R_plan=number(r_plan))
        flag = self._no_order_flag(session, side, stop, r_plan)  # tests 3 to 6
        if flag:
            out.flags.add(flag)
            return out
        shares, rule = self._size(equity, r_plan, p_ref, self.caps[side])
        out.extra["size_rule"] = rule
        if shares is not None and shares <= 0:                  # test 7
            out.flags.add("no_order_zero_size")
            return out
        trade = self._enter(session, out, side, stop, shares)   # test 8
        if trade is None:
            return out
        if rule == "cap":
            trade.flags.add("cap_bound")  # IC-30
        out.trades.append(trade)
        if self.config.is_exec and side * (trade.entry_ref - stop) <= 0:
            self._exit_through_stop(session, out, trade)
        else:
            self._hold(session, out, trade)
        return out

    # -- before the order --------------------------------------------------

    def _opening_inputs(self):
        """§2.7: a paper file reads the entry bar too, and E2 its decision bar."""
        needs_next = self.config.is_paper or self.config.entry_level == "E2"
        return range(OPEN_MIN, (NEXT_BAR if needs_next else RANGE_LAST) + 1)

    def _opening_bars_exist(self, session, out):
        """Test 1: SPEC §2.7.  Records the session when a bar is missing.  IC-72:
        the table decides, also when the candle is flat and only 09:35 is gone.
        IC-76: these bars are read together, whether or not the test ends the day."""
        missing = []
        for m in self._opening_inputs():
            bar = session.bar(m)
            if bar is None:
                missing.append(m)
            else:
                out.read(bar)
        if not missing:
            return True
        by_cause = self.config.settings["opening_gap_record"] == "by_cause"
        if by_cause and all(session.verified_absent(m) for m in missing):
            out.flags.add("no_trade_opening_verified")
        else:
            out.stop("data_quality_unresolved", "opening_input")  # also IC-16
        return False

    @staticmethod
    def _direction_and_stop(session):
        bars = [session.bar(m) for m in range(OPEN_MIN, RANGE_LAST + 1)]
        move = bars[-1].c - bars[0].o
        side = (move > 0) - (move < 0)
        if side == 0:
            return 0, None
        return side, (min(bar.l for bar in bars) if side == 1
                      else max(bar.h for bar in bars))

    def _no_order_flag(self, session, side, stop, r_plan):
        """Tests 3 to 6 of IC-12: the first that applies."""
        if r_plan <= 0:
            return "no_order_zero_risk"  # F-AX2; IC-13 for a paper file
        if not self.config.is_exec:
            return None
        decision_ts, feed = self._times()["decision"], self.config.delays["feed"]
        if side == -1 and self._short_restricted(session.date, decision_ts, feed):
            return "short_restriction"
        if self.config.entry_level == "E2":  # F-AX1, on C[09:35]
            if side * (session.bar(NEXT_BAR).c - stop) <= 0:
                return "skipped_through_stop"
        if session.halt_known(decision_ts, feed):
            return "no_order_halt"  # also when the fill bar exists (§2.5)
        return None

    def _short_restricted(self, date, decision_ts, feed):
        """§2.3, short side: known at the decision."""
        for record in self.market.ssr.get(date, ()):
            if record.get("carried"):
                return True
            if record.get("time") and seconds(record["time"]) + feed <= decision_ts:
                return True
        return False

    def _size(self, equity, r_plan, p_ref, cap):
        """§2.3.  Which term is smaller does not depend on A (§0.3, IC-62)."""
        by_risk, by_cap = self.risk / r_plan, cap / p_ref
        rule = "cap" if by_cap < by_risk else "risk"
        if equity is None:
            return None, rule
        size = equity * min(by_risk, by_cap)
        return size.numerator // size.denominator, rule

    def _times(self):
        """§2.1: the event sequence of the entry order, in seconds."""
        delays = self.config.delays
        end = Fraction((self.decision_bar + 1) * 60)
        available = end + delays["feed"]
        decision = available + delays["wait"]
        submit = decision + delays["proc"]
        return {"end": end, "available": available, "decision": decision,
                "submit": submit, "live": submit + delays["tx"]}

    # -- the entry ---------------------------------------------------------

    def _enter(self, session, out, side, stop, shares):
        """Test 8: the fill reference (§2.5).  Returns the trade or None."""
        settings = self.config.settings
        fill = price_opening(session, self.fill_ref, settings["lifetime_rule"],
                             settings["notrade_record"])
        # IC-50: a fill at an extended price is a proxy at every level; a fill in
        # its own bar has the ordinary class, also under a sensitivity.
        ordinary = (IDEALISED if self.config.is_paper or self.config.entry_level == "E0"
                    else PROXY)
        fill_class = PROXY if fill.extended else ordinary
        if self.config.is_exec:
            out.orders.append(self._opening_row(session, side, shares, fill, fill_class))
        if fill.outcome != "filled":
            if fill.unpriced:
                out.stop(fill.flag, "fill_reference")
            else:
                out.flags.add(fill.flag)
            return None
        out.read(fill.bar)
        trade = Trade(session.date, side, shares, fill.minute, fill.ref,
                      fill.ref + side * self.costs.s_in, fill_class)
        trade.stop = stop
        r_real = side * (fill.ref - stop)
        if self.config.is_exec:  # IC-90; I and f are zero (§5.1)
            trade.entry_volume = fill.bar.v
            trade.risk_at_stop = (r_real + self.costs.s_in + self.costs.s_stop
                                  + 2 * self.costs.c)
        if r_real > 0:
            trade.target = fill.ref + self.target_r * side * r_real
        return trade

    def _opening_row(self, session, side, shares, fill, fill_class):
        times = self._times()
        filled = fill.outcome == "filled"
        return {
            "date": session.date, "kind": "open", "side": side, "shares": shares,
            "decision_bar_end_ts": stamp(times["end"]),
            "data_available_ts": stamp(times["available"]),
            "decision_ts": stamp(times["decision"]),
            "order_submit_ts": stamp(times["submit"]),
            "order_live_ts": stamp(times["live"]),
            "fill_ref_bar_start_ts": stamp(self.fill_ref * 60),
            "lifetime_rule": fill.lifetime_rule,
            "entry_expiry_ts": stamp(fill.expiry),
            "outcome": fill.outcome, "gap_class": fill.gap_class,
            "fill_ts": stamp(fill.minute * 60) if filled else None,
            "ref_price": number(fill.ref),
            "fill_class": fill_class if filled else None,
        }

    # -- the exits ---------------------------------------------------------

    def _exit_through_stop(self, session, out, trade):
        """§2.3, a fill at or beyond the stop: SX-next, with SX-adv beside it.
        `b` is the bar that filled the entry."""
        trade.flags.add("filled_through_stop")
        b = trade.entry_minute
        fill = price_closing(session, b + 1)
        filled = fill.outcome == "filled"
        out.orders.append({
            "date": session.date, "kind": "close", "side": trade.side,
            "shares": trade.shares, "decision_bar_end_ts": None,
            "data_available_ts": None, "decision_ts": None, "order_submit_ts": None,
            # IC-74: a lambda_stop of 60 s or more is accepted, although the
            # order is then live after the open that prices it.
            "order_live_ts": stamp(b * 60 + self.config.lambda_stop),
            "fill_ref_bar_start_ts": stamp((b + 1) * 60),
            "lifetime_rule": None, "entry_expiry_ts": None,
            "outcome": fill.outcome, "gap_class": fill.gap_class,
            "fill_ts": stamp(fill.minute * 60) if filled else None,
            "ref_price": number(fill.ref),
            "fill_class": CONDITIONAL if filled else None,
        })
        if not filled:
            out.stop(fill.flag, "fill_reference")
            return
        out.read(fill.bar)
        if fill.flag:
            trade.flags.add(fill.flag)
        slip = trade.side * self.costs.s_stop
        trade.close(fill.minute, fill.ref, fill.ref - slip, CONDITIONAL, "through_stop",
                    {"normal": "next_bar_open_scenario", "after_halt": "after_halt",
                     "delayed": "delayed"}[fill.kind], fill.bar.v)
        entry_bar = session.bar(b)
        trade.adv_exit_ref = (min(entry_bar.l, fill.ref) if trade.side == 1
                              else max(entry_bar.h, fill.ref))
        trade.adv_exit_price = trade.adv_exit_ref - slip

    def _hold(self, session, out, trade):
        """Scan from the entry bar (§1.1, §2.3); missing minutes by §2.6."""
        for m in range(trade.entry_minute, session.close):
            bar = session.bar(m)
            if bar is not None:
                out.read(bar)
                if self._bar_exit(trade, m, bar):
                    return
            elif m < session.last_minute:  # the last minute: IC-27, below
                name = session.gap_class(m)
                if name == "G-halt":
                    trade.flags.add("carried_through_halt")
                elif name == "G-notrade":
                    trade.flags.add("carried_through_notrade")
                else:
                    out.stop("data_quality_unresolved", "open_position")
                    return
        self._scheduled(session, out, trade)

    def _bar_exit(self, trade, m, bar):
        """Stop and target tests on one bar.  True when the position closed."""
        side, stop, target = trade.side, trade.stop, trade.target
        stopped = bar.l <= stop if side == 1 else bar.h >= stop
        reached = self._target_reached(side, target, bar)
        if stopped:
            if reached:
                trade.flags.add("ambiguous_bar")
            gapped = side * (bar.o - stop) < 0
            ref = bar.o if gapped else stop
            trade.close(m, ref, ref - side * self.costs.s_stop, self._level_class(),
                        "stop", "gap_open" if gapped else "resting_level",
                        self._volume(bar))
            return True
        if reached:
            ref = target
            if self.config.is_paper and side * (bar.o - target) > 0:
                ref = bar.o  # F-A7; an -exec limit order fills at T (§2.3)
            trade.close(m, ref, ref, self._level_class(), "target",
                        volume=self._volume(bar))
            return True
        return False

    def _target_reached(self, side, target, bar):
        extreme = bar.h if side == 1 else bar.l
        beyond = side * (extreme - target)
        if self.config.is_exec:
            return beyond >= self.tick      # through by at least one tick (§2.3)
        return beyond >= 0 if self.target_test == "touch" else beyond > 0

    def _volume(self, bar):
        """IC-90: participation is reported by an -exec file only."""
        return bar.v if self.config.is_exec else None

    def _level_class(self):
        return IDEALISED if self.config.is_paper else "resting_order_level"

    def _scheduled(self, session, out, trade):
        """End of day: §1.1, §2.3, §2.6."""
        exit_ = scheduled_exit(session)
        if exit_.kind is None:
            out.stop(exit_.flag, "scheduled_exit")
            return
        out.read(exit_.bar)
        if exit_.kind == "carried":
            fill_class = CONDITIONAL
            trade.flags.add("scheduled_exit_carried")
        elif self.config.is_paper:
            fill_class = IDEALISED
        else:
            fill_class = "scheduled_close"
            trade.flags.add("scheduled_exit_approx")  # IC-29
        trade.close(exit_.minute, exit_.ref, exit_.ref - trade.side * self.costs.s_out,
                    fill_class, "scheduled", volume=self._volume(exit_.bar))


