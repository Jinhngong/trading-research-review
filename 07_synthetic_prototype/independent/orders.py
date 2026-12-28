"""Pricing an order at a bar's open when that bar is missing (SPEC §2.5), and
the scheduled exit (SPEC §2.6).  Shared by both strategies."""

from collections import namedtuple

# What became of an opening order.  `extended`: priced under an SG lifetime.
Opening = namedtuple(
    "Opening", "outcome minute ref bar gap_class lifetime_rule expiry extended "
               "flag unpriced")
# What became of a closing order.  kind: 'normal', 'after_halt', 'delayed' or
# None when no price is assumed.
Closing = namedtuple("Closing", "outcome minute ref bar gap_class kind flag")
# The scheduled exit.  kind: 'last', 'carried' or None.
Scheduled = namedtuple("Scheduled", "kind minute ref bar flag")


def _search(session, start, resumption):
    """IC-21: move forward one minute at a time to the next bar that exists.
    Verified absences are passed; any other missing minute stops the search.
    `resumption` is None, a time in seconds, or 'never'."""
    for m in range(start, session.close):
        bar = session.usable_bar(m)
        if bar is not None:
            # IC-18: the first bar that ends after the recorded resumption.
            if resumption is None or (resumption != "never"
                                      and (m + 1) * 60 > resumption):
                return "bar", m, bar
        elif not session.verified_absent(m):
            return "gdata", None, None
    return "none", None, None


def _resumption(session, m):
    halt = session.market.halt_covering(session.date, m)
    return "never" if halt.end is None else halt.end


def price_opening(session, ref_minute, lifetime_rule, notrade_record):
    """The opening-orders table of §2.5 and the two sensitivities.  A halt
    known at the decision is tested by the caller: the order is then not sent."""
    expiry = (ref_minute + 1) * 60  # F-AX3; also when the bar exists (IC-22)
    bar = session.usable_bar(ref_minute)
    if bar is not None:
        return Opening("filled", ref_minute, bar.o, bar, None, lifetime_rule,
                       expiry, False, None, False)
    name = session.usable_class(ref_minute)
    if name == "G-halt":
        if lifetime_rule == "SG-reopen":
            found, m, bar = _search(session, ref_minute, _resumption(session, ref_minute))
            if found == "bar":
                return _extended(m, bar, name, lifetime_rule)
            if found == "gdata":
                return _opening_gdata(name, lifetime_rule, expiry)
            expiry = session.close * 60  # IC-23, IC-53
        return Opening("unobservable", None, None, None, name, lifetime_rule,
                       expiry, False, "execution_unobservable", True)
    if name == "G-notrade":
        if lifetime_rule == "SG-nextbar" or notrade_record == "nextbar_fill":
            found, m, bar = _search(session, ref_minute, None)
            if found == "gdata":
                # IC-53: the row shows the run's own lifetime_rule.
                return _opening_gdata(name, lifetime_rule, expiry)
            # `nextbar_fill` makes the SG-nextbar fill the result of record, and
            # an order it extends carries that lifetime (§2.5 [Z5], IC-53).
            lifetime_rule = "SG-nextbar"
            if found == "bar":
                return _extended(m, bar, name, lifetime_rule)
            expiry = session.close * 60  # IC-23, IC-53
        # IC-24: under `unpriced` no return, also when an extended search found
        # no bar.
        return Opening("expired", None, None, None, name, lifetime_rule, expiry,
                       False, "entry_expired_no_print", notrade_record == "unpriced")
    return _opening_gdata(name, lifetime_rule, expiry)


def _extended(m, bar, name, lifetime_rule):
    """A fill inside the extended lifetime: expiry is the end of that bar."""
    return Opening("filled", m, bar.o, bar, name, lifetime_rule, (m + 1) * 60,
                   True, None, False)


def _opening_gdata(name, lifetime_rule, expiry):
    # IC-53: a search that ends at a G-data minute has no sensitivity, so
    # `expiry` is the F-AX3 time.  IC-21: the flag is that of G-data, while
    # gap_class shows the fill-reference minute's own class.
    return Opening("data_quality_unresolved", None, None, None, name or "none",
                   lifetime_rule, expiry, False, "data_quality_unresolved", True)


def price_closing(session, ref_minute):
    """The closing-orders table of §2.5.  A closing order never expires."""
    bar = session.usable_bar(ref_minute)
    if bar is not None:
        return Closing("filled", ref_minute, bar.o, bar, None, "normal", None)
    name = session.usable_class(ref_minute)
    if name in ("G-halt", "G-notrade"):
        halted = name == "G-halt"
        found, m, bar = _search(
            session, ref_minute, _resumption(session, ref_minute) if halted else None)
        if found == "bar":
            if halted:
                return Closing("filled", m, bar.o, bar, name, "after_halt",
                               "exit_after_halt")
            return Closing("filled", m, bar.o, bar, name, "delayed",
                           "exit_ref_delayed")
    # G-data, no class, or no later bar in the session (§2.5: "treated as G-data")
    return Closing("data_quality_unresolved", None, None, None, name or "none",
                   None, "data_quality_unresolved")


def scheduled_exit(session):
    """The final exit at the close of the last regular bar (§2.6, IC-27/28).
    It can lie in the bar that priced the entry: a carried exit when no bar
    exists after that one (IC-83, 7a), and an ordinary one when an extended
    order filled in the last regular bar (7b)."""
    last = session.last_minute
    bar = session.usable_bar(last)
    if bar is not None:
        return Scheduled("last", last, bar.c, bar, None)
    # The class of that minute decides and not the halt record: a halt that begins
    # inside it leaves it G-notrade, and the exit is priced (IC-83, IC-91, IC-64).
    name = session.usable_class(last)
    if name == "G-halt":
        return Scheduled(None, None, None, None, "execution_unobservable")
    if name == "G-notrade":
        # IC-28: only the minutes after the latest bar count.  An unknown minute
        # before it changes nothing in Strategy B; Strategy A has stopped there.
        state, m, bar = session.last_traded(last)
        if state == "bar":
            return Scheduled("carried", m, bar.c, bar, "scheduled_exit_carried")
    return Scheduled(None, None, None, None, "data_quality_unresolved")
