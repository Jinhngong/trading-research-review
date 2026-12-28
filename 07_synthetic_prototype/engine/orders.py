"""Orders priced at a bar's open, and what happens when that bar is missing.

SPEC 2.1 (timing), 2.5 (missing fill reference), IC-17 to IC-26. Used by both
strategies. An order row is written for every order that is sent.
"""
from .common import VERIFIED, fmt_ts, num


class Clock:
    """The timestamps of one decision (SPEC 2.1)."""

    def __init__(self, cfg, bar_end_ts):
        self.bar_end = bar_end_ts
        self.available = bar_end_ts + cfg.feed
        self.decision = self.available + cfg.wait
        self.submit = self.decision + cfg.proc
        self.live = self.submit + cfg.tx


class Fill:
    """Outcome of one order. `minute` and `price` exist only when it is filled."""

    def __init__(self, outcome, minute=None, price=None, fill_class=None, flag=None,
                 context=None, unpriced=False, gap=None, rule=None, expiry=None):
        self.outcome, self.minute, self.price = outcome, minute, price
        self.fill_class, self.flag, self.context = fill_class, flag, context
        self.unpriced, self.gap = unpriced, gap
        self.rule, self.expiry = rule, expiry
        self.live_to_close = False                      # IC-54

    @property
    def filled(self):
        return self.outcome == "filled"


def gap_name(k):
    return "none" if k is None else k


def opening_order(cfg, tab, d, ref, ordinary_class):
    """An order that opens a position, priced at the open of bar `ref`."""
    rule = cfg.settings["lifetime_rule"]
    end = (ref + 1) * 60                                # F-AX3 expiry
    b = tab.bar(d, ref)
    if b is not None:
        return Fill("filled", ref, b.o, ordinary_class, rule=rule, expiry=end)
    k = tab.gap_class(d, ref)
    if k not in VERIFIED:
        return Fill("data_quality_unresolved", flag="data_quality_unresolved",
                    context="fill_reference", unpriced=True, gap=gap_name(k),
                    rule=rule, expiry=end)
    record = cfg.settings["notrade_record"]
    if k == "G-halt":
        extend = rule == "SG-reopen"
        lost = Fill("unobservable", flag="execution_unobservable",
                    context="fill_reference", unpriced=True)
    else:
        extend = rule == "SG-nextbar" or record == "nextbar_fill"
        if extend:
            rule = "SG-nextbar"
        lost = Fill("expired", flag="entry_expired_no_print",
                    unpriced=record == "unpriced",
                    context="fill_reference" if record == "unpriced" else None)
    lost.gap, lost.rule, lost.expiry = k, rule, end
    if not extend:
        return lost
    x, why = tab.next_bar(d, ref)
    if x is not None:
        return Fill("filled", x, tab.bar(d, x).o, "next_bar_open_proxy", gap=k,
                    rule=rule, expiry=(x + 1) * 60)
    if why == "G-data":                                 # IC-21, IC-53
        return Fill("data_quality_unresolved", flag="data_quality_unresolved",
                    context="fill_reference", unpriced=True, gap=k,
                    rule=cfg.settings["lifetime_rule"], expiry=end)
    lost.expiry, lost.live_to_close = tab.close[d] * 60, True       # IC-23, IC-54
    return lost


def closing_order(tab, d, ref, ordinary_class):
    """An order that closes a position. It does not expire (SPEC 2.5)."""
    def nothing(k):
        return Fill("data_quality_unresolved", flag="data_quality_unresolved",
                    context="fill_reference", unpriced=True, gap=k)
    if ref > tab.last(d):                               # no such bar, and no class
        return nothing("none")
    b = tab.bar(d, ref)
    if b is not None:
        return Fill("filled", ref, b.o, ordinary_class)
    k = tab.gap_class(d, ref)
    if k not in VERIFIED:
        return nothing(gap_name(k))
    x, _ = tab.next_bar(d, ref)
    if x is None:
        return nothing(k)
    return Fill("filled", x, tab.bar(d, x).o, "conditional_bar_scenario", gap=k,
                flag="exit_after_halt" if k == "G-halt" else "exit_ref_delayed")


def order_row(d, kind, side, shares, status, clock, ref, fill, live=None):
    """One record of schemas/INTERFACE.md section 3.4."""
    opening = kind == "open"
    return {
        "date": d, "kind": kind, "side": side, "shares": shares,
        "equity_status": status,                        # IC-85
        "decision_bar_end_ts": fmt_ts(clock.bar_end) if clock else None,
        "data_available_ts": fmt_ts(clock.available) if clock else None,
        "decision_ts": fmt_ts(clock.decision) if clock else None,
        "order_submit_ts": fmt_ts(clock.submit) if clock else None,
        "order_live_ts": fmt_ts(clock.live if clock else live),
        "fill_ref_bar_start_ts": fmt_ts(ref * 60),
        "lifetime_rule": fill.rule if opening else None,
        "entry_expiry_ts": fmt_ts(fill.expiry) if opening else None,
        "outcome": fill.outcome, "gap_class": fill.gap,
        "fill_ts": fmt_ts(fill.minute * 60) if fill.filled else None,
        "ref_price": num(fill.price) if fill.filled else None,
        "fill_class": fill.fill_class if fill.filled else None}


def ledger_fields(tab, row, clock, ref, fill, live=None):
    """What ARCH section 6 asks of an order row beside the interface's fields."""
    out = {"total_delay": None if clock is None else clock.live - clock.bar_end,
           "fill_price_source": "bar_open" if fill.filled else None,
           "gap_context": None, "evidence": None}
    if row["gap_class"] is not None:
        out.update(gap_context="fill_reference", evidence=tab.evidence(row["date"], ref))
    return dict(row, **out)
