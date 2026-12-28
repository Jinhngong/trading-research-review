"""Strategy A.  Expected figures are worked by hand from the rule text."""

import unittest

from independent import run
from independent.tests.synth import Data, spec, weekdays

D = weekdays(3)
D0, D1, D2 = D

REC = ("G-halt", "G-notrade", "G-data", None)


def long_day(data, date, entry="100", low="99"):
    """Open 99.5, range low 99 and high 100, C[09:34] = 100: a long, S = 99.
    From 09:35 the market is flat at `entry`."""
    data.bar(date, "09:30", "99.5", "99.8", low, "99.6")
    for t in ("09:31", "09:32", "09:33"):
        data.bar(date, t, "99.6", "99.8", "99.5", "99.7")
    data.bar(date, "09:34", "99.7", "100", "99.7", "100")
    return data.flat(date, "09:35", "15:59", entry)


def short_day(data, date, entry="100"):
    """The mirror: H1 = 101, C[09:34] = 100, a short with S = 101."""
    data.bar(date, "09:30", "100.5", "101", "100.2", "100.4")
    for t in ("09:31", "09:32", "09:33"):
        data.bar(date, t, "100.4", "100.5", "100.2", "100.3")
    data.bar(date, "09:34", "100.3", "100.3", "100", "100")
    return data.flat(date, "09:35", "15:59", entry)


class Paper(unittest.TestCase):
    def test_touch_and_through_at_the_exact_target(self):
        # P = 100, S = 99, R = 1, T = 110. N = min(250/1, 100000/100) = 250.
        data = long_day(Data([D0]), D0).bar(D0, "10:00", "105", "110.00", "105", "108")
        touch = run(data.build(), spec("A1-paper.touch", [D0]))
        trade = touch["trades"][0]
        self.assertEqual((trade["shares"], trade["target"], trade["exit_type"],
                          trade["exit_bar"]), (250, 110.0, "target", "10:00"))
        self.assertEqual(trade["exit_ref"], 110.0)
        self.assertAlmostEqual(trade["net"], 250 * (10 - 0.001), places=9)
        self.assertAlmostEqual(trade["R_budget"], 2499.75 / 250)
        self.assertAlmostEqual(trade["R_stop"], 9.999)
        self.assertEqual(trade["entry_class"], "idealised:zero_latency_next_print")
        self.assertEqual(touch["sessions"][0]["size_rule"], "risk")
        self.assertEqual(touch["orders"], [])
        through = run(data.build(), spec("A1-paper.through", [D0]))["trades"][0]
        self.assertEqual((through["exit_type"], through["exit_ref"]), ("scheduled", 100.0))
        self.assertEqual(through["flags"], [])  # IC-29 is for -exec trades

    def test_gap_beyond_levels_and_both_in_one_bar(self):
        data = long_day(Data(D), D0).bar(D0, "10:00", "98", "98.5", "97", "98")
        long_day(data, D1).bar(D1, "10:00", "112", "113", "111", "112")
        long_day(data, D2).bar(D2, "10:00", "100", "111", "99", "100")
        trades = run(data.build(), spec("A1-paper.touch", D))["trades"]
        self.assertEqual([t["exit_ref"] for t in trades], [98.0, 112.0, 99.0])
        self.assertEqual([t["stop_exit_ref"] for t in trades],
                         ["gap_open", None, "resting_level"])
        self.assertEqual(trades[2]["flags"], ["ambiguous_bar"])

    def test_entry_bar_is_in_the_scan(self):
        data = long_day(Data([D0]), D0).bar(D0, "09:35", "100", "100", "99", "100")
        trade = run(data.build(), spec("A1-paper.touch", [D0]))["trades"][0]
        self.assertEqual((trade["exit_bar"], trade["exit_ref"]), ("09:35", 99.0))

    def test_entry_at_the_stop_sends_no_order(self):  # IC-13
        out = run(long_day(Data([D0]), D0, entry="99").build(), spec("A1-paper.touch", [D0]))
        session = out["sessions"][0]
        self.assertEqual((session["flags"], session["status"], session["ret"]),
                         (["no_order_zero_risk"], "priced", 0.0))
        self.assertEqual((session["R_plan"], session["size_rule"]), (0.0, None))
        self.assertEqual(out["trades"], [])

    def test_cap_binds_and_rounds_down(self):
        # S = 99.99, R = 0.01: 250/0.01 = 25000 against 100000/100.03 = 999.7
        data = long_day(Data([D0]), D0, entry="100.03", low="99.99")
        for t, bar in (("09:30", ("99.99", "100", "99.99", "100")),
                       ("09:31", ("100", "100", "100", "100")),
                       ("09:32", ("100", "100", "100", "100")),
                       ("09:33", ("100", "100", "100", "100")),
                       ("09:34", ("100", "100.02", "100", "100.02"))):
            data.bar(D0, t, *bar)
        out = run(data.build(), spec("A1-paper.touch", [D0]))
        self.assertEqual(out["trades"][0]["shares"], 999)
        self.assertEqual(out["trades"][0]["flags"], ["cap_bound"])
        self.assertEqual(out["sessions"][0]["size_rule"], "cap")

    def test_early_close(self):
        data = Data([D0], closes={D0: "13:00"})
        long_day(data, D0).bar(D0, "12:59", "100", "102", "100", "102")
        # A row the vendor delivers after the calendar close is not used.
        data.bar(D0, "13:00", "50", "50", "50", "50")
        trade = run(data.build(), spec("A1-paper.touch", [D0]))["trades"][0]
        self.assertEqual((trade["exit_bar"], trade["exit_ref"]), ("12:59", 102.0))


class OpeningGap(unittest.TestCase):
    """SPEC §2.7, one row for each class and each file's own opening bars."""

    def case(self, spec_id, time, name, halt=True, overrides=None, **changes):
        data = long_day(Data([D0]), D0).drop(D0, time, name=name)
        if name == "G-halt" and halt:
            data.halt(D0, time + ":00", "09:%02d:00" % (int(time[3:]) + 1))
        out = run(data.build(), spec(spec_id, [D0], overrides=overrides or {}, **changes))
        return out["sessions"][0]

    def test_by_cause(self):
        for time in ("09:30", "09:32", "09:35"):
            for name in REC:
                got = self.case("A1-paper.touch", time, name)
                self.assertIsNone(got["direction"])
                if name in ("G-halt", "G-notrade"):
                    self.assertEqual((got["status"], got["net"], got["ret"], got["flags"],
                                      got["unpriced_context"]),
                                     ("priced", 0.0, 0.0, ["no_trade_opening_verified"], []))
                else:
                    self.assertEqual((got["status"], got["ret"], got["flags"],
                                      got["unpriced_context"]),
                                     ("unpriced", None, ["data_quality_unresolved"],
                                      ["opening_input"]))

    def test_halt_class_without_a_record_is_a_data_gap(self):  # IC-19
        self.assertEqual(self.case("A1-paper.touch", "09:31", "G-halt", halt=False)["flags"],
                         ["data_quality_unresolved"])

    def test_unpriced_any(self):  # IC-16
        for name in REC:
            got = self.case("A1-exec", "09:31", name,
                            overrides={"opening_gap_record": "unpriced_any"})
            self.assertEqual((got["status"], got["flags"], got["unpriced_context"]),
                             ("unpriced", ["data_quality_unresolved"], ["opening_input"]))

    def test_one_data_gap_among_verified_ones(self):
        data = long_day(Data([D0]), D0).drop(D0, "09:31", name="G-notrade")
        data.drop(D0, "09:33", name="G-data")
        got = run(data.build(), spec("A1-exec", [D0]))["sessions"][0]
        self.assertEqual(got["flags"], ["data_quality_unresolved"])

    def test_bar_0935_by_level(self):
        # E1 reads nothing from bar 09:35.  E2 needs it as its decision bar.
        self.assertEqual(self.case("A1-exec", "09:35", None)["status"], "priced")
        self.assertEqual(self.case("A1-exec", "09:35", None, entry_level="E2")
                         ["unpriced_context"], ["opening_input"])
        # At E0 it is the fill reference: §2.5 and not §2.7.
        got = self.case("A1-exec", "09:35", "G-notrade", entry_level="E0")
        self.assertEqual((got["flags"], got["direction"]), (["entry_expired_no_print"], 1))


class FillReference(unittest.TestCase):
    """SPEC §2.5, opening orders."""

    def data(self, name, until="09:36", halt=None):
        data = long_day(Data([D0]), D0).flat(D0, "09:40", "15:59", "101")
        data.drop(D0, "09:36", until, name)
        if halt:
            data.halt(D0, *halt)
        return data

    def go(self, data, **changes):
        out = run(data.build(), spec("A1-exec", [D0], **changes))
        return out, out["sessions"][0], out["orders"]

    def test_present(self):
        out, session, orders = self.go(long_day(Data([D0]), D0))
        order = orders[0]
        self.assertEqual(
            [order[k] for k in ("decision_bar_end_ts", "data_available_ts", "decision_ts",
                                "order_submit_ts", "order_live_ts", "fill_ref_bar_start_ts",
                                "entry_expiry_ts", "fill_ts")],
            ["09:35:00", "09:35:01", "09:35:01.5", "09:35:01.75", "09:35:02",
             "09:36:00", "09:37:00", "09:36:00"])
        self.assertEqual((order["outcome"], order["gap_class"], order["fill_class"],
                          order["lifetime_rule"]),
                         ("filled", None, "next_bar_open_proxy", "F-AX3"))
        self.assertEqual(out["trades"][0]["flags"], ["scheduled_exit_approx"])
        self.assertEqual(out["trades"][0]["exit_class"], "scheduled_close")

    def test_unknown_halt(self):
        data = self.data("G-halt", "09:38", ("09:35:30", "09:39:00"))
        out, session, orders = self.go(data)
        self.assertEqual((session["status"], session["flags"], session["unpriced_context"]),
                         ("unpriced", ["execution_unobservable"], ["fill_reference"]))
        self.assertEqual((orders[0]["outcome"], orders[0]["gap_class"]),
                         ("unobservable", "G-halt"))
        # SG-reopen: the first bar that ends after the resumption (IC-18).
        out, session, orders = self.go(data, overrides={"lifetime_rule": "SG-reopen"})
        self.assertEqual((orders[0]["outcome"], orders[0]["fill_ts"],
                          orders[0]["entry_expiry_ts"]), ("filled", "09:39:00", "09:40:00"))
        self.assertEqual((session["status"], out["trades"][0]["entry_bar"]),
                         ("priced", "09:39"))
        # SG-nextbar does not touch a halt gap (IC-22).
        out, session, orders = self.go(data, overrides={"lifetime_rule": "SG-nextbar"})
        self.assertEqual((orders[0]["outcome"], orders[0]["entry_expiry_ts"]),
                         ("unobservable", "09:37:00"))

    def test_known_halt_even_when_the_fill_bar_exists(self):
        # In force at decision_ts = 09:35:01.5 and over before 09:36.
        data = long_day(Data([D0]), D0).halt(D0, "09:34:58", "09:35:40")
        out, session, orders = self.go(data)
        self.assertEqual((session["flags"], session["ret"], orders),
                         (["no_order_halt"], 0.0, []))
        # Its notice arrives after the decision: the order is sent.
        data = long_day(Data([D0]), D0).halt(D0, "09:35:01", "09:35:40")
        out, session, orders = self.go(data)
        self.assertEqual(len(orders), 1)

    def test_notrade_minute(self):
        data = self.data("G-notrade", "09:39")
        out, session, orders = self.go(data)
        self.assertEqual((session["status"], session["ret"], session["flags"]),
                         ("priced", 0.0, ["entry_expired_no_print"]))
        self.assertEqual((orders[0]["outcome"], orders[0]["entry_expiry_ts"],
                          orders[0]["fill_class"]), ("expired", "09:37:00", None))
        for overrides in ({"lifetime_rule": "SG-nextbar"}, {"notrade_record": "nextbar_fill"}):
            out, session, orders = self.go(data, overrides=overrides)
            self.assertEqual((orders[0]["lifetime_rule"], orders[0]["entry_expiry_ts"],
                              orders[0]["ref_price"], session["status"]),
                             ("SG-nextbar", "09:41:00", 101.0, "priced"))
        out, session, orders = self.go(data, overrides={"notrade_record": "unpriced"})
        self.assertEqual((session["status"], session["flags"], session["unpriced_context"]),
                         ("unpriced", ["entry_expired_no_print"], ["fill_reference"]))
        out, session, orders = self.go(data, overrides={"lifetime_rule": "SG-reopen"})
        self.assertEqual(session["flags"], ["entry_expired_no_print"])

    def test_nextbar_that_finds_none(self):  # IC-23
        data = self.data("G-notrade", "15:59")
        out, session, orders = self.go(data, overrides={"lifetime_rule": "SG-nextbar"})
        self.assertEqual((session["status"], session["ret"], session["flags"],
                          orders[0]["entry_expiry_ts"]),
                         ("priced", 0.0, ["entry_expired_no_print"], "16:00:00"))

    def test_data_gap(self):
        for name in ("G-data", None):
            out, session, orders = self.go(self.data(name))
            self.assertEqual((session["flags"], session["unpriced_context"],
                              orders[0]["outcome"], orders[0]["gap_class"]),
                             (["data_quality_unresolved"], ["fill_reference"],
                              "data_quality_unresolved", name or "none"))
        # The search meets a data gap before a bar (IC-21).
        data = self.data("G-notrade").drop(D0, "09:37", name="G-data")
        out, session, orders = self.go(data, overrides={"lifetime_rule": "SG-nextbar"})
        self.assertEqual((session["flags"], orders[0]["outcome"], orders[0]["gap_class"]),
                         (["data_quality_unresolved"], "data_quality_unresolved", "G-notrade"))


class ThroughStop(unittest.TestCase):
    """SPEC §2.3, a fill at or beyond the stop."""

    def data(self):
        data = long_day(Data([D0]), D0)
        data.bar(D0, "09:36", "98.9", "99.4", "98.2", "99.3")
        return data.bar(D0, "09:37", "99.1", "99.5", "99", "99.4")

    def go(self, data):
        return run(data.build(), spec("A1-exec", [D0], cost={
            "scenario": "fixture", "s_in": "0.01", "s_out": "0.02", "s_stop": "0.03",
            "c": "0.005"}))

    def test_next_open_and_adverse(self):
        out = self.go(self.data())
        trade, close = out["trades"][0], out["orders"][1]
        self.assertEqual((trade["exit_type"], trade["stop_exit_ref"], trade["exit_bar"],
                          trade["exit_ref"], trade["exit_class"]),
                         ("through_stop", "next_bar_open_scenario", "09:37", 99.1,
                          "conditional_bar_scenario"))
        # entry 98.91, exit 99.07, commission 0.01
        self.assertAlmostEqual(trade["result_per_share"], 0.15)
        self.assertAlmostEqual(trade["adv_exit_price"], 98.17)
        self.assertAlmostEqual(trade["adv_net"], 250 * (98.17 - 98.91 - 0.01))
        self.assertAlmostEqual(trade["R_real"], -0.1)
        self.assertIsNone(trade["R_stop"])
        self.assertIsNone(trade["target"])
        self.assertEqual(trade["flags"], ["filled_through_stop"])
        self.assertEqual((close["kind"], close["order_live_ts"], close["decision_ts"],
                          close["fill_ref_bar_start_ts"], close["entry_expiry_ts"]),
                         ("close", "09:36:00.5", None, "09:37:00", None))

    def test_fill_exactly_at_the_stop(self):
        data = self.data().bar(D0, "09:36", "99", "99.4", "98.8", "99.3")
        self.assertEqual(self.go(data)["trades"][0]["exit_type"], "through_stop")

    def test_missing_next_bar(self):
        data = self.data().drop(D0, "09:37", "09:38", "G-notrade")
        trade = self.go(data)["trades"][0]
        self.assertEqual((trade["exit_bar"], trade["stop_exit_ref"], trade["flags"]),
                         ("09:39", "delayed", ["exit_ref_delayed", "filled_through_stop"]))
        data = self.data().drop(D0, "09:37", "09:38", "G-halt").halt(
            D0, "09:36:50", "09:39:20")
        trade = self.go(data)["trades"][0]
        self.assertEqual((trade["exit_bar"], trade["stop_exit_ref"], trade["flags"]),
                         ("09:39", "after_halt", ["exit_after_halt", "filled_through_stop"]))
        out = self.go(self.data().drop(D0, "09:37", name="G-data"))
        self.assertEqual((out["sessions"][0]["status"], out["trades"][0]["exit_type"],
                          out["trades"][0]["shares"], out["orders"][1]["outcome"]),
                         ("unpriced", None, 250, "data_quality_unresolved"))
        out = self.go(self.data().drop(D0, "09:37", "15:59", "G-notrade"))
        self.assertEqual(out["sessions"][0]["flags"],
                         ["data_quality_unresolved", "filled_through_stop"])


class OpenPosition(unittest.TestCase):
    """SPEC §2.6 and the exits of §5.2."""

    def go(self, data, **changes):
        out = run(data.build(), spec("A1-exec", [D0], **changes))
        return out["sessions"][0], out["trades"][0]

    def test_target_needs_one_tick_through_and_fills_at_the_level(self):
        data = long_day(Data([D0]), D0).bar(D0, "10:00", "105", "110", "105", "109")
        self.assertEqual(self.go(data)[1]["exit_type"], "scheduled")
        data.bar(D0, "10:00", "112", "112", "111", "111")
        trade = self.go(data, cost={"scenario": "S1"})[1]
        # P_in = 100.01; the target is measured from the reference price.
        self.assertEqual((trade["exit_type"], trade["exit_ref"], trade["exit_price"]),
                         ("target", 110.0, 110.0))
        self.assertAlmostEqual(trade["result_per_share"], 9.99 - 0.007)

    def test_stop_is_worse_of_level_and_open(self):
        data = long_day(Data([D0]), D0).bar(D0, "10:00", "98.5", "99.2", "98", "99")
        trade = self.go(data, cost={"scenario": "S2"})[1]
        self.assertEqual((trade["exit_ref"], trade["stop_exit_ref"], trade["exit_class"]),
                         (98.5, "gap_open", "resting_order_level"))
        self.assertAlmostEqual(trade["exit_price"], 98.48)

    def test_carried_minutes(self):
        data = long_day(Data([D0]), D0).drop(D0, "10:00", "10:02", "G-halt")
        data.halt(D0, "10:00:00", "10:03:00").drop(D0, "11:00", name="G-notrade")
        data.bar(D0, "10:03", "98", "98", "97", "98")
        session, trade = self.go(data)
        self.assertEqual((trade["exit_bar"], trade["exit_ref"], trade["flags"]),
                         ("10:03", 98.0, ["carried_through_halt"]))
        # The gap at 11:00 comes after the exit and has no effect.
        self.assertNotIn("carried_through_notrade", session["flags"])

    def test_data_gap_stops_the_session(self):
        data = long_day(Data([D0]), D0).drop(D0, "10:00")
        session, trade = self.go(data)
        self.assertEqual((session["status"], session["unpriced_context"]),
                         ("unpriced", ["open_position"]))
        self.assertEqual((trade["exit_ref"], trade["result_per_share"], trade["net"],
                          trade["shares"], trade["R_real"]), (None, None, None, 250, 1.0))

    def test_scheduled_exit_by_class(self):
        base = lambda: long_day(Data([D0]), D0).bar(D0, "15:57", "100", "103", "100", "103")
        session, trade = self.go(base().drop(D0, "15:58", "15:59", "G-notrade"))
        self.assertEqual((trade["exit_bar"], trade["exit_ref"], trade["exit_class"],
                          trade["flags"]),
                         ("15:57", 103.0, "conditional_bar_scenario",
                          ["carried_through_notrade", "scheduled_exit_carried"]))
        data = base().drop(D0, "15:59", name="G-halt").halt(D0, "15:59:00", None)
        session, trade = self.go(data)
        self.assertEqual((session["flags"], session["unpriced_context"], trade["exit_ref"]),
                         (["execution_unobservable"], ["scheduled_exit"], None))
        for name in ("G-data", None):
            session, trade = self.go(base().drop(D0, "15:59", name=name))
            self.assertEqual((session["flags"], session["unpriced_context"]),
                             (["data_quality_unresolved"], ["scheduled_exit"]))
        # The same for a paper file (paper_gap_rule = as_exec).
        out = run(base().drop(D0, "15:59", name="G-notrade").build(),
                  spec("A1-paper.touch", [D0]))
        # 15:58 is the latest existing bar, flat at 100.
        self.assertEqual((out["trades"][0]["exit_ref"], out["trades"][0]["exit_class"]),
                         (100.0, "conditional_bar_scenario"))


class BeforeTheOrder(unittest.TestCase):
    def test_short_sale_restriction(self):
        for record, flagged in (({"date": D0, "carried": True}, True),
                                ({"date": D0, "time": "09:35:00"}, True),
                                ({"date": D0, "time": "09:35:00.5"}, True),
                                ({"date": D0, "time": "09:35:01"}, False)):
            data = short_day(Data([D0]), D0)
            data.ssr.append(record)
            out = run(data.build(), spec("A1-exec", [D0]))  # decision_ts 09:35:01.5
            self.assertEqual(out["sessions"][0]["flags"] == ["short_restriction"], flagged)
        # It removes no long entry.
        data = long_day(Data([D0]), D0)
        data.ssr.append({"date": D0, "carried": True})
        self.assertEqual(len(run(data.build(), spec("A1-exec", [D0]))["trades"]), 1)

    def test_e2_check(self):
        data = long_day(Data([D0]), D0).bar(D0, "09:35", "100", "100", "98", "99")
        got = run(data.build(), spec("A1-exec", [D0], entry_level="E2"))
        self.assertEqual((got["sessions"][0]["flags"], got["orders"]),
                         (["skipped_through_stop"], []))
        self.assertEqual(len(run(data.build(), spec("A1-exec", [D0]))["trades"]), 1)
        data.bar(D0, "09:35", "100", "100", "98", "99.01")
        got = run(data.build(), spec("A1-exec", [D0], entry_level="E2"))
        self.assertEqual((got["orders"][0]["decision_bar_end_ts"],
                          got["trades"][0]["entry_bar"]), ("09:36:00", "09:37"))

    def test_planned_risk_from_a_broken_bar(self):
        # An open below its own range is used as delivered in Strategy A.
        data = Data([D0]).bar(D0, "09:30", "98", "100", "100", "100")
        data.bar(D0, "09:34", "100", "100", "100", "99")  # close below every low
        got = run(data.build(), spec("A1-exec", [D0]))["sessions"][0]
        self.assertEqual((got["direction"], got["R_plan"], got["flags"]),
                         (1, -1.0, ["no_order_zero_risk"]))

    def test_zero_size_and_caps(self):
        data = long_day(Data([D0]), D0)
        out = run(data.build(), spec("A1-exec", [D0], overrides={"A_0": "50"}))
        self.assertEqual((out["sessions"][0]["flags"], out["sessions"][0]["size_rule"]),
                         (["no_order_zero_size"], "risk"))
        out = run(data.build(), spec("A2-exec", [D0], margin={"scenario": "M-maint-ref"}))
        self.assertEqual(out["trades"][0]["shares"], 250)  # 332.5 against 250
        out = run(data.build(), spec("A2-exec", [D0], overrides={"A_0": "25000"},
                                     margin={"scenario": "fixture", "long": "0.5",
                                             "short": "1"}))
        self.assertEqual((out["trades"][0]["shares"], out["trades"][0]["flags"]),
                         (125, ["cap_bound", "scheduled_exit_approx"]))


class Equity(unittest.TestCase):
    """SPEC §0.3, rules 3 and 4, and `fre`."""

    def setUp(self):
        dates = weekdays(5)
        data = Data(dates)
        long_day(data, dates[0]).flat(dates[0], "10:00", "15:59", "101")
        long_day(data, dates[1]).drop(dates[1], "10:00", name="G-data")
        long_day(data, dates[2]).flat(dates[2], "10:00", "15:59", "102")
        # dates[3] is flat: d = 0
        long_day(data, dates[4]).drop(dates[4], "09:36", name="G-notrade")
        self.dates, self.data = dates, data.build()

    def test_compound(self):
        out = run(self.data, spec("A1-exec", self.dates))
        s = out["sessions"]
        self.assertEqual([x["status"] for x in s],
                         ["priced", "unpriced", "unpriced", "priced", "priced"])
        self.assertEqual([x["A"] for x in s], [25000.0, 25250.0, None, None, None])
        self.assertEqual([x["equity_status"] for x in s],
                         ["known", "known", "unknown", "unknown", "unknown"])
        self.assertEqual(s[2]["flags"], ["equity_unknown", "scheduled_exit_approx"])
        self.assertEqual(s[2]["unpriced_context"], [])
        self.assertEqual(s[2]["size_rule"], "risk")
        self.assertEqual((s[3]["ret"], s[3]["flags"]), (0.0, []))                    # rule 3
        self.assertEqual((s[4]["ret"], s[4]["flags"]), (0.0, ["entry_expired_no_print"]))
        trade = out["trades"][2]                                                     # rule 4
        self.assertEqual((trade["shares"], trade["net"], trade["R_budget"],
                          trade["result_per_share"], trade["R_stop"]),
                         (None, None, None, 2.0, 2.0))
        self.assertIsNone(out["orders"][2]["shares"])
        cell = out["cell"]
        self.assertEqual((cell["class"], cell["unpriced_own"], cell["unpriced_equity_only"],
                          cell["equity_unknown_from"], cell["headline"]),
                         ("incomplete", [self.dates[1]], [self.dates[2]], self.dates[2], None))
        self.assertEqual((cell["descriptive"]["n"], cell["descriptive"]["of"]), (1, 5))
        self.assertAlmostEqual(cell["descriptive"]["total_return"], 0.01)
        self.assertAlmostEqual(cell["or_high"]["total_return"], 1.01 ** 3 - 1)

    def test_fre(self):
        out = run(self.data, spec("A1-exec", self.dates, overrides={"equity_rule": "fre"}))
        s = out["sessions"]
        self.assertEqual([x["status"] for x in s],
                         ["priced", "unpriced", "priced", "priced", "priced"])
        self.assertEqual({x["A"] for x in s}, {25000.0})
        self.assertAlmostEqual(out["cell"]["descriptive"]["total_return"], 0.03)
        self.assertEqual(out["cell"]["descriptive"]["n"], 4)
        self.assertIsNone(out["cell"]["equity_unknown_from"])

    def test_own_reason_and_unknown_equity(self):  # IC-38
        dates = self.dates[:3]
        data = Data(dates)
        long_day(data, dates[0]).drop(dates[0], "10:00")
        long_day(data, dates[1]).drop(dates[1], "09:31")
        long_day(data, dates[2]).drop(dates[2], "09:31", name="G-notrade")
        s = run(data.build(), spec("A1-paper.touch", dates))["sessions"]
        self.assertEqual(s[1]["flags"], ["data_quality_unresolved", "equity_unknown"])
        self.assertEqual((s[2]["status"], s[2]["flags"], s[2]["equity_status"]),
                         ("priced", ["no_trade_opening_verified"], "unknown"))


class Recovery(unittest.TestCase):
    def test_flag_only_when_read(self):  # IC-10
        data = long_day(Data([D0]), D0).drop(D0, "09:36", name="G-data")
        data.recover(D0, "09:36", "100", "100", "100", "100")
        out = run(data.build(), spec("A1-exec", [D0]))
        self.assertEqual(out["sessions"][0]["status"], "priced")
        self.assertIn("recovered_second_source", out["sessions"][0]["flags"])
        self.assertEqual(out["cell"]["class"], "complete_recovered")
        data = long_day(Data([D0]), D0).drop(D0, "09:35", name="G-data")
        data.recover(D0, "09:35", "100", "100", "100", "100")
        out = run(data.build(), spec("A1-exec", [D0]))  # E1 never reads 09:35
        self.assertEqual(out["cell"]["class"], "complete")

    def test_unusable_source_and_invalid_bar(self):
        for adjusted, proof in ((True, True), (False, False)):
            data = long_day(Data([D0]), D0).drop(D0, "09:36")
            data.recover(D0, "09:36", "100", "100", "100", "100", adjusted, proof)
            self.assertEqual(run(data.build(), spec("A1-exec", [D0]))["sessions"][0]
                             ["status"], "unpriced")
        data = long_day(Data([D0]), D0).bar(D0, "10:00", "100", "NaN", "100", "100")
        self.assertEqual(run(data.build(), spec("A1-exec", [D0]))["sessions"][0]
                         ["unpriced_context"], ["open_position"])  # IC-07
        data.recover(D0, "10:00", "100", "100", "100", "100")      # IC-08
        self.assertEqual(run(data.build(), spec("A1-exec", [D0]))["sessions"][0]
                         ["status"], "priced")


class Notebooks(unittest.TestCase):
    def data(self, high="110"):
        data = long_day(Data(D[:2]), D1)
        return data.bar(D1, "10:00", "105", high, "105", "108")

    def test_decimal_target_misses_the_double_level(self):
        # §1.3: entry 100, low 99: the coded target is 110.00000000000001.
        out = run(self.data().build(), spec("A-nb2026", D[:2]))
        self.assertEqual(out["trades"][0]["target"], 100 * (1 + 10 * abs(99 / 100 - 1)))
        self.assertEqual(out["trades"][0]["exit_type"], "scheduled")
        out = run(self.data("110.01").build(), spec("A-nb2026", D[:2]))
        self.assertEqual(out["trades"][0]["exit_type"], "target")
        self.assertEqual([s["row"] for s in out["sessions"]], ["first", "processed"])
        self.assertIsNone(out["cell"])

    def test_2025_has_no_target_unless_a_fixture_sets_it(self):
        out = run(self.data("150").build(), spec("A-nb2025", D[:2]))
        self.assertEqual((out["trades"][0]["target"], out["trades"][0]["exit_type"]),
                         (None, "scheduled"))
        out = run(self.data("150").build(),
                  spec("A-nb2025", D[:2], overrides={"target_R": "10"}))
        self.assertEqual(out["trades"][0]["exit_type"], "target")

    def test_rows_are_counted_and_days_can_be_absent(self):
        data = long_day(Data(D), D1).drop(D1, "09:31", name="G-data")
        data.drop(D2, "09:35", "15:59")  # five rows: no trade (IC-05)
        out = run(data.build(), spec("A-nb2026", D))
        # Rows 09:30 and 09:32 to 09:35 are the range; the entry is 09:36.
        self.assertEqual(out["trades"][0]["entry_bar"], "09:36")
        self.assertEqual((out["sessions"][2]["row"], out["sessions"][2]["direction"],
                          out["sessions"][2]["net"]), ("processed", None, 0.0))
        self.assertEqual(out["sessions"][2]["aum"], out["sessions"][1]["aum"])
        data = long_day(Data(D), D2).drop(D1, "09:30", "15:59")
        out = run(data.build(), spec("A-nb2026", D))
        self.assertEqual([s["row"] for s in out["sessions"]], ["first", "absent", "processed"])
        self.assertIsNone(out["sessions"][1]["aum"])

    def test_early_close_kept_or_removed(self):
        data = Data(D[:2], closes={D1: "13:00"})
        long_day(data, D1).flat(D1, "13:00", "13:04", "104")
        for spec_id, price in (("A-nb2025", 100.0), ("A-nb2026", 100.0)):
            data.flat(D1, "12:59", "12:59", "100")
            out = run(data.build(), spec(spec_id, D[:2]))
            trade = out["trades"][0]
            self.assertEqual(trade["exit_bar"], "15:59" if spec_id == "A-nb2025" else "12:59")


if __name__ == "__main__":
    unittest.main()
