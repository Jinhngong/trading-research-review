"""Strategy A, paper and -exec files (SPEC 1.1, 1.2, 2.1 to 2.7)."""
from fractions import Fraction

from .common import OPEN, VERIFIED, floor, m2t, num
from .orders import Clock, closing_order, ledger_fields, opening_order, order_row
from .session import Session, new_trade

RANGE = range(OPEN, OPEN + 5)               # bars 09:30 to 09:34
M0934, M0935 = OPEN + 4, OPEN + 5


def sign(x):
    return (x > 0) - (x < 0)


class Plan:
    """What the decision fixed: nothing here is read from a later bar."""


def run_session(cfg, tab, led, eq, d):
    s = Session(d, eq, cfg)
    s.fields = dict.fromkeys(("direction", "stop", "P_ref", "R_plan", "size_rule"))
    paper = cfg.family == "paper"
    clock = Clock(cfg, (M0934 if cfg.level != "E2" else M0935) * 60 + 60)
    with led.decision(d, "entry", clock.decision):
        plan = decide(cfg, tab, s, d, clock, paper)
    if plan is not None:
        shares, rule = size(cfg, eq, plan)
        s.fields["size_rule"] = rule
        if shares is not None and shares <= 0:
            s.flag("no_order_zero_size")                # SPEC 0.3
        else:
            enter(cfg, tab, led, s, d, plan, shares, rule, clock, paper)
    return s


def decide(cfg, tab, s, d, clock, paper):
    """Tests 1 to 6 of IC-12. Returns a Plan, or None when no order is sent."""
    needed = list(RANGE)
    if paper or cfg.level == "E2":
        needed.append(M0935)                            # SPEC 2.7
    with tab.led.where("opening_input"):
        bars = {m: s.see(tab.bar(d, m)) for m in needed}
    missing = [tab.gap_class(d, m) for m in needed if bars[m] is None]
    if missing:
        if (cfg.settings["opening_gap_record"] == "by_cause"
                and all(k in VERIFIED for k in missing)):
            s.flag("no_trade_opening_verified")
        else:
            s.fail("data_quality_unresolved", "opening_input")
        return None
    p = Plan()
    first, last = bars[OPEN], bars[M0934]
    p.d = sign(last.c - first.o)
    s.fields["direction"] = p.d
    if p.d == 0:
        return None
    p.S = (min(bars[m].l for m in RANGE) if p.d == 1
           else max(bars[m].h for m in RANGE))
    p.P_ref = bars[M0935].o if paper else last.c
    p.R_plan = p.d * (p.P_ref - p.S)
    s.fields.update(stop=p.S, P_ref=p.P_ref, R_plan=p.R_plan)
    if p.R_plan <= 0:                                   # F-A3, F-AX2
        s.flag("no_order_zero_risk")
        return None
    if paper:
        return p
    if p.d == -1 and tab.short_restricted(d, clock.decision, cfg.feed):
        s.flag("short_restriction")
        return None
    if cfg.level == "E2" and p.d * (bars[M0935].c - p.S) <= 0:      # F-AX1
        s.flag("skipped_through_stop")
        return None
    if tab.known_halt(d, clock.decision, cfg.feed):
        s.flag("no_order_halt")
        return None
    return p


def size(cfg, eq, p):
    """(shares, which term set it). Shares are None when A is unknown."""
    per_risk = Fraction(cfg.fixed["risk_fraction"]) / p.R_plan
    per_cap = cfg.cap[p.d] / p.P_ref
    rule = "cap" if per_cap < per_risk else "risk"      # IC-30
    if not eq.known:
        return None, rule
    return floor(min(eq.A * per_risk, eq.A * per_cap)), rule


def enter(cfg, tab, led, s, d, p, shares, rule, clock, paper):
    ref = {None: M0935, "E0": M0935, "E1": M0935 + 1, "E2": M0935 + 2}[cfg.level]
    if paper:
        b, fc = tab.bar(d, ref), "idealised:zero_latency_next_print"
        minute, price = ref, b.o
    else:
        fc = ("idealised:zero_latency_next_print" if cfg.level == "E0"
              else "next_bar_open_proxy")
        f = opening_order(cfg, tab, d, ref, fc)
        row = order_row(d, "open", p.d, shares, s.eq.status, clock, ref, f)
        s.orders.append(row)
        led.order(**dict(ledger_fields(tab, row, clock, ref, f), level=cfg.level, notional_at_fill=num(
            shares * f.price / s.eq.A) if f.filled and shares else None))
        if not f.filled:
            if f.unpriced:
                s.fail(f.flag, f.context)
            else:
                s.flag(f.flag)
            return
        minute, price, fc = f.minute, f.price, f.fill_class
    s.see(tab.bar(d, minute))
    t = new_trade(d, p.d, shares, m2t(minute), price, price + p.d * cfg.s_in, fc)
    t["stop"], t["_R_real"] = p.S, p.d * (price - p.S)
    if rule == "cap":
        t["flags"].add("cap_bound")
    s.trades.append(t)
    if t["_R_real"] <= 0:                               # -exec only: F-A3 stops paper
        through_stop(cfg, tab, led, s, d, t, minute)
        return
    t["target"] = price + Fraction(cfg.fixed["target_R"]) * p.d * t["_R_real"]
    scan(cfg, tab, s, d, t, minute, paper)


def leave(cfg, t, minute, ref, price, fill_class, kind, stop_ref=None):
    t.update(exit_bar=m2t(minute), exit_ref=ref, exit_price=price,
             exit_class=fill_class, exit_type=kind, stop_exit_ref=stop_ref)
    t["rps"] = t["side"] * (price - t["entry_price"]) - 2 * cfg.c


def through_stop(cfg, tab, led, s, d, t, b):
    """SPEC 2.3: the fill stands; the exit is a later order (SX-next, SX-adv)."""
    side = t["side"]
    t["flags"].add("filled_through_stop")
    f = closing_order(tab, d, b + 1, "conditional_bar_scenario")
    row = order_row(d, "close", side, t["shares"], s.eq.status, None, b + 1, f,
                    live=b * 60 + cfg.lambda_stop)
    s.orders.append(row)
    led.order(**dict(ledger_fields(tab, row, None, b + 1, f), level=cfg.level,
                     entry_fill_ts=b * 60, exit_live_ts=b * 60 + cfg.lambda_stop,
                     stop_exit_delay=cfg.lambda_stop))
    if not f.filled:
        s.fail(f.flag, f.context)
        return
    s.see(tab.bar(d, f.minute))
    t["flags"].update(x for x in [f.flag] if x)
    stop_ref = {None: "next_bar_open_scenario", "exit_after_halt": "after_halt",
                "exit_ref_delayed": "delayed"}[f.flag]
    leave(cfg, t, f.minute, f.price, f.price - side * cfg.s_stop,
          "conditional_bar_scenario", "through_stop", stop_ref)
    fill_bar = tab.bar(d, b)
    adv = min(fill_bar.l, f.price) if side == 1 else max(fill_bar.h, f.price)
    t["adv_exit_ref"], t["adv_exit_price"] = adv, adv - side * cfg.s_stop
    t["adv_rps"] = side * (t["adv_exit_price"] - t["entry_price"]) - 2 * cfg.c


def scan(cfg, tab, s, d, t, start, paper):
    """The resting stop and target, then the scheduled exit (SPEC 1.1, 2.3, 2.6)."""
    side, S, T = t["side"], t["stop"], t["target"]
    last = tab.last(d)
    ideal = "idealised:zero_latency_next_print"
    resting = ideal if paper else "resting_order_level"
    test, tick = cfg.fixed["target_test"], Fraction(cfg.fixed.get("tick", "0"))
    for m in range(start, last + 1):
        b = s.see(tab.bar(d, m))
        if b is None:
            if m == last:
                break                                   # IC-27
            k = tab.gap_class(d, m)
            tab.led.gap(tab, d, m, "open_position")
            if k not in VERIFIED:
                s.fail("data_quality_unresolved", "open_position")
                return
            t["flags"].add("carried_through_halt" if k == "G-halt"
                           else "carried_through_notrade")
            continue
        near, far = (b.l, b.h) if side == 1 else (b.h, b.l)
        stop_hit = side * (near - S) <= 0
        reach = side * (far - T)
        target_hit = {"touch": reach >= 0, "through": reach > 0,
                      "through by one tick": reach >= tick}[test]
        if stop_hit:
            if target_hit:
                t["flags"].add("ambiguous_bar")
            beyond = side * (b.o - S) < 0
            ref = b.o if beyond else S
            leave(cfg, t, m, ref, ref - side * cfg.s_stop, resting, "stop",
                  "gap_open" if beyond else "resting_level")
            return
        if target_hit:
            ref = b.o if paper and side * (b.o - T) > 0 else T
            leave(cfg, t, m, ref, ref, resting, "target")
            return
    scheduled_exit(cfg, tab, s, d, t, last, ideal if paper else "scheduled_close",
                   approx=not paper)


def scheduled_exit(cfg, tab, s, d, t, last, ordinary, approx):
    """The close of the last regular bar, and SPEC 2.6 when it is missing.
    Used by both strategies."""
    side = t["side"]
    b = s.see(tab.bar(d, last))
    if b is not None and tab.close_ok(b):
        m, fc = last, ordinary
        if approx:
            t["flags"].add("scheduled_exit_approx")
    else:
        k = tab.gap_class(d, last) if b is None else "G-data"
        if b is None:
            tab.led.gap(tab, d, last, "scheduled_exit")
        if k == "G-halt":
            s.fail("execution_unobservable", "scheduled_exit")
            return
        m = tab.latest_bar(d, last) if k == "G-notrade" else None
        if m is None:
            s.fail("data_quality_unresolved", "scheduled_exit")
            return
        b, fc = s.see(tab.bar(d, m)), "conditional_bar_scenario"
        t["flags"].add("scheduled_exit_carried")
    leave(cfg, t, m, b.c, b.c - side * cfg.s_out, fc, "scheduled")
