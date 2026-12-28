"""Strategy B, paper and -exec files (SPEC 4.1 to 4.9)."""
from fractions import Fraction

from .common import OPEN, VERIFIED, floor, m2t, num
from .orders import Clock, Fill, closing_order, ledger_fields, opening_order, order_row
from .session import Session, new_trade
from .strategy_a import scheduled_exit
from .windows import band_window, earlier, observation, session_close, vol_window

SAME = "idealised:same_print_as_decision"
FIRST_TAU = 10 * 60


class Day:
    """State of one session while its decisions are taken."""

    def __init__(self, cfg, tab, led, eq, s, d):
        self.cfg, self.tab, self.led, self.eq, self.s, self.d = cfg, tab, led, eq, s, d
        self.paper = cfg.family == "paper"
        self.rule = cfg.fixed["position_rule"]          # B0, B1-paper or B1-code
        self.b2 = cfg.spec_id.startswith("B2")
        self.pos, self.trade = 0, None                  # the position held now
        self.pending = []                               # (fill minute, side after it)
        self.tp_v = self.v = 0                          # running VWAP sums
        self.vwap_to, self.vwap_known = OPEN, True


def run_session(cfg, tab, led, eq, d):
    s = Session(d, eq, cfg)
    s.fields = dict.fromkeys(("Oday", "pc_status", "PC_raw", "PC", "vol_window_status",
                              "sigma_d", "vol_dates"))
    day = Day(cfg, tab, led, eq, s, d)
    first = Clock(cfg, FIRST_TAU * 60)
    with led.decision(d, "session_inputs", first.decision):
        go = session_inputs(day)
    if go:
        for tau in range(FIRST_TAU, tab.close[d], 30):
            if not decide(day, tau):
                return s
        finish_day(day)
    return s


def session_inputs(day):
    """IC-14, steps 1 to 3. True when the decisions are to be taken."""
    cfg, tab, s, d = day.cfg, day.tab, day.s, day.d
    before = earlier(tab, d, cfg.history_start)
    pc_rule, w_rule = cfg.settings["pc_rule"], cfg.settings["window_rule"]
    with day.led.where("band_window"):
        day.bands = {tau: band_window(tab, d, tau - 1, before, w_rule)
                     for tau in range(FIRST_TAU, tab.close[d], 30)}
    with day.led.where("vol_window"):
        vol = vol_window(tab, before, pc_rule) if day.b2 else None

    with day.led.where("opening_input"):
        b = s.see(tab.bar(d, OPEN))
    day.O = b.o if b is not None and tab.open_ok(b) else None
    with day.led.where("previous_close"):
        pc = session_close(tab, before[0], pc_rule) if before else None
    kind, raw, day.PC = None, None, None
    if pc is not None:
        kind, raw, day.PC = pc.kind, pc.price, pc.price
        status = pc.status
        if cfg.fixed["previous_close"] != "raw" and d in tab.dividends and raw is not None:
            if tab.dividends[d] is None:                # SPEC 4.8: as case 3
                kind, status, day.PC = "unknown", "undefined", None     # IC-60
            else:
                day.PC = raw - Fraction(tab.dividends[d])
        s.fields.update(pc_status=status, PC_raw=raw, PC=day.PC)
        if status == "carried":                         # SPEC 4.8, case 2
            s.flag("pc_carried")
        used = None if pc.bar is None else s.see(tab.bar(before[0], pc.bar))
        if day.led.on:                                  # ARCH 6: pc_status and its source
            day.led.window(
                session=d, decision="session_inputs", what="pc", status=status, rule=pc_rule,
                price=num(raw), sources=None if used is None else [
                    [before[0], m2t(pc.bar), "second" if used.recovered else "primary"]],
                dividend=tab.dividends.get(d) if cfg.fixed["previous_close"] != "raw"
                else None)
    s.fields["Oday"] = day.O
    if vol:
        s.fields.update(vol_window_status=vol.status, sigma_d=vol.sigma,
                        vol_dates=vol.dates)
        sources = []
        for x in vol.dates or ():
            with day.led.where("vol_window"):
                c = session_close(tab, x, pc_rule)
            s.see(tab.bar(x, c.bar))
            sources.append([x, c.status, m2t(c.bar)])
        if day.led.on:                                  # ARCH 6: vol_window_source_dates
            day.led.window(session=d, decision="session_inputs", what="vol",
                           status=vol.status, rule=cfg.settings["vol_window_rule"],
                           sources=sources, returns=max(0, len(sources) - 1), divisor=13)
    day.vol = vol

    if any(w.status == "insufficient_history" for w in day.bands.values()) or (
            vol and vol.status == "insufficient_history"):
        s.warmup = True
        return False
    opening = None if b is not None else tab.gap_class(d, OPEN)
    verified_open = b is None and opening in VERIFIED
    facts = [("no_trade_vol_undefined", vol and vol.status == "undefined_market_fact"),
             ("no_trade_pc_undefined", kind == "absent"),
             ("no_trade_opening_verified", verified_open and
              cfg.settings["opening_gap_record"] == "by_cause")]
    if any(x for _, x in facts):
        s.flag(*[n for n, x in facts if x])
        return False
    unknown = [n for n, x in (("previous_close", kind != "value"),
                              ("opening_input", day.O is None)) if x]
    if unknown:
        s.fail("data_quality_unresolved", *unknown)
        return False
    size_day(day)
    return True


def size_day(day):
    """Share counts for a long and a short, fixed for the day (SPEC 4.3, 4.6)."""
    cfg, A = day.cfg, day.eq.value()
    lever = {1: Fraction(1), -1: Fraction(1)}
    if day.b2:
        if day.vol.status == "unresolved":
            day.shares = {1: None, -1: None}
            return
        sd = day.vol.sigma
        lever = {k: cap if sd == 0 else min(cap, Fraction(cfg.fixed["vol_target"]) / sd)
                 for k, cap in cfg.cap.items()}
    day.shares = {k: None if A is None else floor(A * x / day.O)
                  for k, x in lever.items()}


# ---- one decision ------------------------------------------------------------
def decide(day, tau):
    """One decision. False when modelling stops here (IC-37)."""
    s, d = day.s, day.d
    clock = Clock(day.cfg, tau * 60)
    settle(day, tau)
    band = day.bands[tau]
    rec = {"date": d, "tau": m2t(tau), "p": None, "sigma": None, "UB": None, "LB": None,
           "vwap": None, "band_window_status": band.status, "window_dates": band.dates,
           "passed_over": band.passed, "position_before": day.pos,
           "action": "unresolved", "flags": []}
    s.decisions.append(rec)
    flags = set()
    with day.led.decision(d, m2t(tau), clock.decision):
        with day.led.where("decision_bar"):
            p, carried = decision_price(day, tau)
        with day.led.where("vwap_input"):
            vwap = None if day.rule == "B0" else read_vwap(day, tau)
        for x in band.dates or ():                      # IC-10
            s.see(day.tab.bar(x, OPEN))
            s.see(day.tab.bar(x, tau - 1))
    if day.led.on:                                      # ARCH 6: window_source_dates
        day.led.window(session=d, decision=m2t(tau), what="band", status=band.status,
                       rule=day.cfg.settings["window_rule"], passed_over=band.passed,
                       sources=band.dates and [
                           [x, observation(day.tab, x, tau - 1)[0]] for x in band.dates])
    unknown = []
    if p is None:
        unknown.append("decision_bar")
    if day.rule != "B0" and not day.vwap_known:
        unknown.append("vwap_input")
    if band.status == "unresolved":
        unknown.append("band_window")
    if unknown or (day.rule != "B0" and vwap is None):
        s.fail("data_quality_unresolved", *unknown)
        return False
    if carried:
        flags.add("decision_price_carried")
    rec.update(p=num(p), vwap=num(vwap))
    UB = LB = None
    if band.sigma is not None:
        UB = max(day.O, day.PC) * (1 + band.sigma)
        LB = min(day.O, day.PC) * (1 - band.sigma)
        rec.update(sigma=num(band.sigma), UB=num(UB), LB=num(LB))
        if vwap is not None:                            # IC-90, F-B4
            s.band_vwap[0] += UB < p < vwap
            s.band_vwap[1] += vwap < p < LB
    go = True
    if UB is None:                                      # W-strict, SPEC 4.5 [U2]
        flags.add("band_undefined_market_fact")
        if day.pending:
            rec["action"] = "working"
        elif day.pos and day.cfg.settings["strict_undefined_action"] == "exit":
            flags.add("closed_band_undefined")
            rec["action"] = "close"
            go = change(day, tau, clock, 0, flags)
        else:
            rec["action"] = "none"
            if day.pos:
                flags.add("held_band_undefined")
    elif day.pending:                                   # IC-26
        rec["action"] = "working"
    else:
        want = target_position(day.rule, day.pos, p, UB, LB, vwap)
        rec["action"] = action_name(day.pos, want)
        if want != day.pos:
            go = change(day, tau, clock, want, flags)
    rec["flags"] = sorted(flags)
    s.flag(*flags)
    return go


def decision_price(day, tau):
    """(p, carried): the close of the bar that ends at tau (SPEC 2.6)."""
    tab, d, m = day.tab, day.d, tau - 1
    b = tab.bar(d, m)
    x = m if b is not None else tab.latest_bar(d, m)
    if x is None:
        return None, False
    b = day.s.see(tab.bar(d, x))
    if not tab.close_ok(b):                             # bar 09:30 only (IC-07)
        return None, False
    return b.c, x != m


def read_vwap(day, tau):
    """Bars 09:30 to tau-1. A verified gap had no volume; a data gap is unknown.
    The decision bar itself is reported as decision_bar, not as a VWAP input."""
    tab, d = day.tab, day.d
    whole = True
    for m in range(OPEN, tau):
        b = tab.bar(d, m)
        if m < day.vwap_to:
            continue
        if b is not None and tab.close_ok(b):
            day.s.see(b)
            day.tp_v += (b.h + b.l + b.c) / 3 * b.v
            day.v += b.v
        elif b is not None or tab.gap_class(d, m) not in VERIFIED:
            whole = False
            if m != tau - 1:
                day.vwap_known = False
    day.vwap_to = tau
    return day.tp_v / day.v if whole and day.vwap_known and day.v else None


def target_position(rule, pos, p, UB, LB, vwap):
    """SPEC 4.2. The position the rule wants after this decision."""
    if rule == "B0":
        return 1 if p > UB else -1 if p < LB else pos
    if rule == "B1-code":
        return 1 if p > UB and p > vwap else -1 if p < LB and p < vwap else 0
    closed = 0                                          # B1-paper: exit check first
    if pos == 1 and p < max(UB, vwap) or pos == -1 and p > min(LB, vwap):
        closed, pos = pos, 0
    if pos == 0:
        if p > UB and closed != 1:
            return 1
        if p < LB and closed != -1:
            return -1
    return pos


def action_name(pos, want):
    if want == pos:
        return "none"
    if want == 0:
        return "close"
    side = "long" if want == 1 else "short"
    return ("open_" if pos == 0 else "reverse_to_") + side


# ---- orders ------------------------------------------------------------------
def settle(day, tau):
    """Orders whose fill bar starts before tau have changed the position (IC-26)."""
    while day.pending and day.pending[0][0] < tau:
        day.pos = day.pending.pop(0)[1]


def change(day, tau, clock, want, flags):
    """Send the closing leg, then the opening leg. Each follows its own table."""
    cfg, tab, s, d = day.cfg, day.tab, day.s, day.d
    ref = tau - 1 if day.paper else tau if cfg.level == "E0" else tau + 1
    ordinary = (SAME if day.paper else "idealised:zero_latency_next_print"
                if cfg.level == "E0" else "next_bar_open_proxy")
    here = tab.bar(d, ref) if day.paper else None
    ok, was = True, day.pos
    if was:
        f = (Fill("filled", ref, here.c, SAME) if here is not None
             else closing_order(tab, d, ref, ordinary))
        t = day.trade
        record(day, "close", was, t["shares"], clock, ref, f)
        if "closed_band_undefined" in flags:
            t["flags"].add("closed_band_undefined")
        if f.filled:
            if f.flag:
                t["flags"].add(f.flag)
            exit_trade(cfg, t, f)
            s.see(tab.bar(d, f.minute))
            place(day, f.minute, 0)
        else:
            s.fail(f.flag, f.context)
            ok = False
    if want:
        ok = open_leg(day, clock, ref, ordinary, here, want, flags) and ok
    return ok


def open_leg(day, clock, ref, ordinary, here, want, flags):
    cfg, tab, s, d = day.cfg, day.tab, day.s, day.d
    if day.paper:                                       # IC-20
        halted = here is None and tab.gap_class(d, ref) == "G-halt"
    else:
        halted = tab.known_halt(d, clock.decision, cfg.feed)
    if halted:
        flags.add("no_order_halt")
        return True
    shares = day.shares[want]
    if shares is not None and shares <= 0:              # IC-33
        flags.add("no_order_zero_size")
        return True
    f = (Fill("filled", ref, here.c, SAME) if here is not None
         else opening_order(cfg, tab, d, ref, ordinary))
    record(day, "open", want, shares, clock, ref, f)
    if not f.filled:
        if f.flag in ("entry_expired_no_print", "execution_unobservable"):
            flags.add(f.flag)
        if f.unpriced:
            s.fail(f.flag, f.context)
            return False
        if f.live_to_close:                             # IC-54: never fills, still live
            place(day, tab.close[d], want)
        return True
    s.see(tab.bar(d, f.minute))
    day.trade = new_trade(d, want, shares, m2t(f.minute), f.price,
                          f.price + want * cfg.s_in, f.fill_class)
    s.trades.append(day.trade)
    if day.b2 and day.vol.status == "unresolved":       # SPEC 4.9: modelling goes on
        s.fail("data_quality_unresolved", "vol_window")
    place(day, f.minute, want)
    return True


def place(day, minute, side):
    """The position changes when the fill bar starts; settle() applies it."""
    day.pending.append((minute, side))


def exit_trade(cfg, t, f):
    side = t["side"]
    t.update(exit_bar=m2t(f.minute), exit_ref=f.price,
             exit_price=f.price - side * cfg.s_out, exit_class=f.fill_class,
             exit_type="signal")
    t["rps"] = side * (t["exit_price"] - t["entry_price"]) - 2 * cfg.c


def record(day, kind, side, shares, clock, ref, f):
    if day.paper:
        return
    row = order_row(day.d, kind, side, shares, day.eq.status, clock, ref, f)
    day.s.orders.append(row)
    A = day.eq.value()
    day.led.order(**dict(ledger_fields(day.tab, row, clock, ref, f), level=day.cfg.level, notional_at_fill=num(
        shares * f.price / A) if f.filled and shares and A else None))


def finish_day(day):
    """The scheduled exit of whatever is still held (SPEC 4.1, 2.6)."""
    settle(day, day.tab.close[day.d])
    if day.pos and day.trade["exit_type"] is None:
        scheduled_exit(day.cfg, day.tab, day.s, day.d, day.trade,
                       day.tab.last(day.d), SAME if day.paper else "scheduled_close",
                       approx=not day.paper)
