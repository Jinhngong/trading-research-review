"""IC-43 to IC-88, added to the specification in versions 0.2 to 0.4 and kept or
reworded in 0.6 (IC-83, IC-89 and IC-90 are in test_version06): one test for each that shows in an output.  Expected figures are worked by hand.

CHANGED marks a test that the build before that version of the text failed."""

import unittest

from independent import InputError, run
from independent.tests import test_code_files as code
from independent.tests.synth import Data, run_tested, spec, weekdays
from independent.tests.test_a import D, D0, D1, D2, long_day, short_day
from independent.tests.test_b import DATES, T, at, go, history

IDEAL_A = "idealised:zero_latency_next_print"
IDEAL_B = "idealised:same_print_as_decision"
PROXY = "next_bar_open_proxy"


def run_a(data, spec_id="A1-exec", dates=(D0,), test_inputs=None, **changes):
    return run_tested(data.build(), spec(spec_id, list(dates), **changes), test_inputs)


class NotebookFiles(unittest.TestCase):
    def test_ic_43_44_short_side(self):
        # Close of row five 100 under the first open 100.5: short at row six's open.
        data = short_day(short_day(Data(D[:2]), D0), D1)
        stop = abs(101.0 / 100.0 - 1)
        for spec_id, exact_touch in (("A-nb2026", True), ("A-nb2025", False)):
            target = 100.0 * (1 - 10.0 * stop)
            data.bar(D1, "10:00", "95", "95", repr(target), "95")
            tested = None if exact_touch else {"target_R": "10"}
            out = run_a(data, spec_id, D[:2], test_inputs=tested)
            trade = out["trades"][0]
            self.assertEqual((trade["side"], trade["entry_bar"], trade["entry_ref"]),
                             (-1, "09:35", 100.0))
            self.assertEqual((trade["stop"], trade["target"], out["sessions"][1]["stop_ratio"]),
                             (100.0 * (1 + stop), target, stop))
            self.assertEqual(trade["exit_type"], "target" if exact_touch else "scheduled")
        data.bar(D1, "09:50", "100", repr(100.0 * (1 + stop)), "100", "100")
        self.assertEqual(run_a(data, "A-nb2026", D[:2])["trades"][0]["exit_type"], "stop")

    def test_ic_45_a_negative_count_is_not_tested(self):  # CHANGED
        # D1: 1000 shares (the cap) and a stop filled at 50, so 25000 - 50001 is
        # left; D2: floor(4 * -25001 / 100) shares.  The capital itself cannot be
        # negative (IC-89).
        data = long_day(long_day(long_day(Data(D), D0), D1, low="99.9"), D2)
        for t in ("09:31", "09:32", "09:33", "09:34"):
            data.bar(D1, t, "99.95", "100", "99.9", "100")
        data.bar(D1, "09:30", "99.95", "100", "99.9", "99.95").bar(D1, "10:00", 50, 50, 50, 50)
        out = run_a(data, "A-nb2026", D)
        self.assertEqual([t["shares"] for t in out["trades"]], [1000, -1001])
        self.assertAlmostEqual(out["sessions"][2]["A"], -25001)
        out = run_a(data, "A-nb2026", D[:2], test_inputs={"A_0": "0"})
        self.assertEqual((out["trades"], out["sessions"][1]["net"]), ([], 0.0))

    def test_ic_46_session_carries_the_flags_of_its_trade(self):  # CHANGED
        data = long_day(long_day(Data(D[:2]), D0), D1).bar(D1, "10:00", 100, 111, 98, 100)
        out = run_a(data, "A-nb2026", D[:2])
        self.assertEqual((out["trades"][0]["exit_type"], out["trades"][0]["flags"]),
                         ("stop", ["ambiguous_bar"]))
        self.assertEqual([s["flags"] for s in out["sessions"]], [[], ["ambiguous_bar"]])
        # Beside the flag of a recovered bar that the scan read.
        data.drop(D1, "10:00").recover(D1, "10:00", 100, 111, 98, 100)
        out = run_a(data, "A-nb2026", D[:2])
        self.assertEqual(out["sessions"][1]["flags"],
                         ["ambiguous_bar", "recovered_second_source"])


class ClassesAndFlags(unittest.TestCase):
    def test_ic_47_code_file_fills(self):
        out = code.go(code.signal_day(code.market(), code.DATES[15]), "B1-code-py")
        self.assertEqual({(t["entry_class"], t["exit_class"]) for t in out["trades"]},
                         {(IDEAL_B, IDEAL_B)})

    def test_ic_48_50_first_bar_after_a_resumption(self):
        data = long_day(Data([D0]), D0).drop(D0, "09:36", "09:37", "G-halt")
        data.halt(D0, "09:35:30", "09:38:20")
        out = run_a(data, overrides={"lifetime_rule": "SG-reopen"})
        order = out["orders"][0]
        # The bar 09:38 starts 20 s before the recorded resumption.
        self.assertEqual((order["fill_ts"], order["fill_class"], order["entry_expiry_ts"],
                          order["lifetime_rule"]),
                         ("09:38:00", PROXY, "09:39:00", "SG-reopen"))
        self.assertEqual(out["sessions"][0]["flags"], ["scheduled_exit_approx"])

    def test_ic_50_an_extended_fill_at_e0_is_a_proxy(self):
        data = long_day(Data([D0]), D0).drop(D0, "09:35", name="G-notrade")
        for setting in ({"notrade_record": "nextbar_fill"}, {"lifetime_rule": "SG-nextbar"}):
            out = run_a(data, entry_level="E0", overrides=setting)
            self.assertEqual((out["trades"][0]["entry_bar"], out["trades"][0]["entry_class"],
                              out["trades"][0]["flags"]),
                             ("09:36", PROXY, ["scheduled_exit_approx"]))

    def test_ic_50_a_fill_in_its_own_bar_has_the_ordinary_class(self):
        data = long_day(Data([D0]), D0)
        for rule in ("F-AX3", "SG-reopen", "SG-nextbar"):
            for level, name in (("E0", IDEAL_A), ("E1", PROXY)):
                out = run_a(data, entry_level=level, overrides={"lifetime_rule": rule})
                self.assertEqual(out["trades"][0]["entry_class"], name)

    def test_ic_51_pc_carried_in_a_settled_session(self):
        data = history().drop(DATES[13], "15:59", name="G-notrade")
        data.drop(T, "09:30", name="G-notrade")
        self.assertEqual(at(go(data, "B1-paper"), T)["flags"],
                         ["no_trade_opening_verified", "pc_carried"])
        data = history().drop(DATES[4], "15:59", name="G-notrade")
        s = at(go(data, "B1-paper", first=DATES[0]), DATES[5])
        self.assertEqual((s["status"], s["pc_status"], s["flags"]), ("warmup", "carried", []))

    def test_ic_52_strategy_b_has_no_carried_through_flag(self):
        data = history().flat(T, "09:59", "15:59", "102")
        data.drop(T, "10:10", "10:12", "G-notrade").drop(T, "10:40", "10:42", "G-halt")
        data.halt(T, "10:40:00", "10:43:00")
        out = go(data, "B1-exec.code")
        self.assertEqual((at(out, T)["status"], at(out, T)["flags"]),
                         ("priced", ["scheduled_exit_approx"]))


class Orders(unittest.TestCase):
    def order(self, data, **overrides):
        out = run_a(data, overrides=overrides)
        order = out["orders"][0]
        return (order["lifetime_rule"], order["entry_expiry_ts"], order["outcome"],
                order["gap_class"], order["fill_ts"])

    def test_ic_53_what_an_opening_row_shows(self):
        def gap(end=None, then=None):
            data = long_day(Data([D0]), D0).drop(D0, "09:36", end, "G-notrade")
            return data.drop(D0, then, name="G-data") if then else data
        # The setting extends the order: a later bar, and no later bar.
        for setting in ({"notrade_record": "nextbar_fill"}, {"lifetime_rule": "SG-nextbar"}):
            self.assertEqual(self.order(gap(), **setting),
                             ("SG-nextbar", "09:38:00", "filled", "G-notrade", "09:37:00"))
            self.assertEqual(self.order(gap("15:59"), **setting),
                             ("SG-nextbar", "16:00:00", "expired", "G-notrade", None))
        # The setting does not apply to the gap's class, or the bar exists.
        self.assertEqual(self.order(gap(), lifetime_rule="SG-reopen"),
                         ("SG-reopen", "09:37:00", "expired", "G-notrade", None))
        self.assertEqual(self.order(long_day(Data([D0]), D0), notrade_record="nextbar_fill"),
                         ("F-AX3", "09:37:00", "filled", None, "09:36:00"))
        # A search that ends at a G-data minute has no sensitivity.
        self.assertEqual(self.order(gap(then="09:37"), lifetime_rule="SG-nextbar"),
                         ("SG-nextbar", "09:37:00", "data_quality_unresolved", "G-notrade",
                          None))

    def test_ic_53_nextbar_fill_that_extends_nothing(self):  # CHANGED
        data = long_day(Data([D0]), D0).drop(D0, "09:36", name="G-notrade")
        data.drop(D0, "09:37", name="G-data")
        self.assertEqual(self.order(data, notrade_record="nextbar_fill"),
                         ("F-AX3", "09:37:00", "data_quality_unresolved", "G-notrade", None))

    def test_ic_54_extended_order_without_a_bar_stays_working(self):
        data = history().flat(T, "09:59", "10:00", "102")
        data.drop(T, "10:01", "15:59", "G-notrade")
        actions = lambda out: [d["action"] for d in out["decisions"]]
        out = go(data, "B1-exec.code", overrides={"lifetime_rule": "SG-nextbar"})
        self.assertEqual(actions(out), ["open_long"] + ["working"] * 11)
        self.assertEqual((at(out, T)["status"], at(out, T)["ret"]), ("priced", 0.0))
        # Under F-AX3 the order is gone and each later decision is taken (IC-25).
        out = go(data, "B1-exec.code")
        self.assertEqual(actions(out), ["open_long"] * 12)

    def test_ic_55_both_halves_of_a_reversal(self):
        # Long at 10:01; at 11:00 a reversal.  The halt starts after the decision.
        data = history().flat(T, "09:59", "10:58", "102").flat(T, "10:59", "15:59", "98")
        data.drop(T, "11:01", "11:02", "G-halt").halt(T, "11:00:30", "11:03:00")
        out = go(data, "B1-exec.code")
        close, opening = out["orders"][-2:]
        self.assertEqual((close["kind"], close["outcome"], close["fill_ts"]),
                         ("close", "filled", "11:03:00"))
        self.assertEqual((opening["kind"], opening["outcome"], opening["fill_ts"]),
                         ("open", "unobservable", None))
        trade, = out["trades"]
        self.assertEqual((trade["exit_bar"], trade["exit_ref"], trade["net"]),
                         ("11:03", 98.0, None))
        self.assertAlmostEqual(trade["result_per_share"], -4.0)
        self.assertEqual((at(out, T)["status"], out["decisions"][-1]["tau"]),
                         ("unpriced", "11:00"))

    def test_ic_56_known_halt_before_the_share_count(self):
        data = history().flat(T, "09:59", "15:59", "102").drop(T, "10:00", "10:04", "G-halt")
        data.halt(T, "10:00:00", "10:05:00")
        out = go(data, "B1-exec.code", test_inputs={"A_0": "50"})
        self.assertEqual([d["flags"] for d in out["decisions"]][:2],
                         [["no_order_halt"], ["no_order_zero_size"]])


class DecisionsAndSessions(unittest.TestCase):
    def test_ic_57_a_missing_decision_bar_is_listed_alone(self):
        for other, context in ((None, ["decision_bar"]), ("G-notrade", ["decision_bar"]),
                               ("G-data", ["decision_bar", "vwap_input"])):
            data = history().drop(T, "10:29", name="G-data")
            if other:
                data.drop(T, "10:15", name=other)
            self.assertEqual(at(go(data, "B1-paper"), T)["unpriced_context"], context)

    def test_ic_58_an_unresolved_decision(self):  # CHANGED
        # The price is carried and the band is unknown: nothing was decided.
        data = history().flat(T, "09:59", "10:28", "102").drop(T, "10:29", name="G-notrade")
        data.drop(DATES[9], "10:29", name="G-data")
        out = go(data, "B1-exec.code")
        d = out["decisions"][-1]
        self.assertEqual((d["tau"], d["action"], d["flags"], d["position_before"]),
                         ("10:30", "unresolved", [], 1))
        self.assertEqual((d["band_window_status"], d["window_dates"], d["passed_over"]),
                         ("unresolved", None, None))
        self.assertEqual({d[k] for k in ("p", "sigma", "UB", "LB", "vwap")}, {None})
        self.assertEqual(at(out, T)["flags"], ["data_quality_unresolved"])
        # A decision left open by its own bar still shows a complete window.
        d = go(history().drop(T, "10:29", name="G-data"), "B1-exec.code")["decisions"][-1]
        self.assertEqual((d["band_window_status"], d["window_dates"], d["passed_over"],
                          d["sigma"]), ("complete", DATES[13::-1], [], None))

    def test_ic_58_76_a_recovered_date_in_the_window_shown(self):  # CHANGED
        data = history().drop(DATES[9], "10:29").recover(DATES[9], "10:29", 101, 101, 101, 101)
        data.drop(T, "10:29", name="G-data")
        out = go(data, "B1-paper")
        self.assertIn(DATES[9], out["decisions"][-1]["window_dates"])
        self.assertEqual(at(out, T)["flags"],
                         ["data_quality_unresolved", "recovered_second_source"])

    def test_ic_59_unknown_input_while_an_order_is_working(self):
        data = history().flat(T, "09:59", "15:59", "102").drop(T, "10:01", "10:35", "G-notrade")
        rule = {"lifetime_rule": "SG-nextbar"}
        out = go(data, "B1-exec.code", overrides=rule)
        self.assertEqual([d["action"] for d in out["decisions"]][:3],
                         ["open_long", "working", "none"])
        data.drop(DATES[9], "10:29", name="G-data")
        out = go(data, "B1-exec.code", overrides=rule)
        self.assertEqual([d["action"] for d in out["decisions"]], ["open_long", "unresolved"])
        self.assertEqual(at(out, T)["unpriced_context"], ["band_window"])

    def test_ic_60_a_missing_dividend_amount(self):
        data = history().drop(DATES[13], "15:59", name="G-notrade")
        data.dividends.append({"ex_date": T, "amount": None})
        shown = lambda s: (s["pc_status"], s["PC_raw"], s["PC"], s["flags"])
        self.assertEqual(shown(at(go(data, "B1-exec.code"), T)),
                         ("undefined", 101.0, None, ["data_quality_unresolved"]))
        self.assertEqual(shown(at(go(data, "B1-exec.text"), T)),
                         ("carried", 101.0, 101.0, ["pc_carried"]))

    def test_ic_61_context_of_a_verified_gap(self):
        shown = lambda s: (s["status"], s["flags"], s["unpriced_context"])
        data = long_day(Data([D0]), D0).drop(D0, "09:36", name="G-notrade")
        out = run_a(data, overrides={"notrade_record": "unpriced"})
        self.assertEqual(shown(out["sessions"][0]),
                         ("unpriced", ["entry_expired_no_print"], ["fill_reference"]))
        opening = ("unpriced", ["data_quality_unresolved"], ["opening_input"])
        data = long_day(Data([D0]), D0).drop(D0, "09:32", name="G-notrade")
        out = run_a(data, overrides={"opening_gap_record": "unpriced_any"})
        self.assertEqual(shown(out["sessions"][0]), opening)
        out = go(history().drop(T, "09:30", name="G-notrade"), "B1-paper",
                 overrides={"opening_gap_record": "unpriced_any"})
        self.assertEqual(shown(at(out, T)), opening)

    def test_ic_62_size_rule_without_a_usable_equity(self):
        data = long_day(Data(D[:2]), D0).drop(D0, "10:00", name="G-data")
        long_day(data, D1)
        out = run_a(data, dates=D[:2])
        self.assertEqual([(s["equity_status"], s["size_rule"]) for s in out["sessions"]],
                         [("known", "risk"), ("unknown", "risk")])
        s = run_a(long_day(Data([D0]), D0), test_inputs={"A_0": "0"})["sessions"][0]
        self.assertEqual((s["size_rule"], s["flags"]), ("risk", ["no_order_zero_size"]))
        # Below zero after a loss: 250 shares, a stop at 99 filled at 1 (A = 250).
        data = long_day(Data(D[:2]), D0).bar(D0, "10:00", 1, 1, 1, 1)
        long_day(data, D1)
        out = run_a(data, dates=D[:2], test_inputs={
            "A_0": "250", "cap": {"long": "4", "short": "4"}})
        self.assertEqual([(s["A"], s["size_rule"], s["flags"]) for s in out["sessions"]],
                         [(250.0, "risk", []), (52.0, "risk", ["no_order_zero_size"])])


class SecondSource(unittest.TestCase):
    def session(self, data, **changes):
        s = run_a(data, "A1-paper.touch", **changes)["sessions"][0]
        return s["status"], s["flags"]

    def test_ic_63_an_unusable_source_contradicts_nothing(self):
        for source, expected in (({}, ("priced", ["recovered_second_source"])),
                                 ({"adjusted": True}, ("priced", ["carried_through_notrade"])),
                                 ({"proof": False}, ("priced", ["carried_through_notrade"]))):
            data = long_day(Data([D0]), D0).drop(D0, "10:00", name="G-notrade")
            data.recover(D0, "10:00", 100, 100, 100, 100, **source)
            self.assertEqual(self.session(data), expected)

    def test_ic_64_nothing_is_recovered_inside_a_halt_record(self):  # CHANGED (invalid bar)
        unknown = ("unpriced", ["data_quality_unresolved"])
        for name, expected in (("G-halt", ("priced", ["carried_through_halt"])),
                               ("G-notrade", ("priced", ["carried_through_notrade"])),
                               ("G-data", unknown), (None, unknown), ("invalid", unknown)):
            data = long_day(Data([D0]), D0).halt(D0, "09:59:30", "10:01:00")
            if name == "invalid":
                data.bar(D0, "10:00", 100, 100, 100, "NaN")
            else:
                data.drop(D0, "10:00", name=name)
            data.recover(D0, "10:00", 100, 100, 100, 100)
            self.assertEqual(self.session(data), expected, name)
        # A record that covers part of the minute is not a record of it.
        data = long_day(Data([D0]), D0).halt(D0, "09:59:30", "10:00:40")
        data.bar(D0, "10:00", 100, 100, 100, "NaN").recover(D0, "10:00", 100, 100, 100, 100)
        self.assertEqual(self.session(data), ("priced", ["recovered_second_source"]))

    def test_ic_65_recovered_minute_before_a_verified_last_one(self):
        S = DATES[13]
        shown = lambda s: (s["pc_status"], s["PC_raw"], s["flags"])
        data = history().drop(S, "15:59", name="G-notrade").drop(S, "15:58", name="G-data")
        data.recover(S, "15:58", "100.5", "100.5", "100.5", "100.5")
        self.assertEqual(shown(at(go(data, "B0-paper"), T)),
                         ("carried", 100.5, ["pc_carried", "recovered_second_source"]))
        # A recovered minute that no rule read sets no flag.
        data = history().drop(S, "15:59", name="G-notrade").drop(S, "15:50", name="G-data")
        data.recover(S, "15:50", 99, 99, 99, 99)
        self.assertEqual(shown(at(go(data, "B0-paper"), T)), ("carried", 101.0, ["pc_carried"]))

    def test_ic_66_strict_with_a_data_gap_behind_a_verified_minute(self):
        S = DATES[13]
        for name, flags in (("G-halt", ["no_trade_pc_undefined"]),
                            ("G-data", ["data_quality_unresolved"])):
            data = history().drop(S, "15:59", name="G-notrade").drop(S, "15:58", name=name)
            data.halt(S, "15:58:00", "15:59:00")
            s = at(go(data, "B0-paper", overrides={"pc_rule": "strict"}), T)
            self.assertEqual((s["pc_status"], s["flags"]), ("undefined", flags))


class ReadTogether(unittest.TestCase):
    """IC-76: which recovered bars set the flag."""
    FLAG = "recovered_second_source"

    def recovered(self, data, date, time):
        row = data.bars[date][int(time[:2]) * 60 + int(time[3:])]
        return data.drop(date, time).recover(date, time, *row[:4])

    def test_ic_76_notebook_first_six_rows(self):  # CHANGED (no direction)
        for d0_flat, rows, time, flagged in (
                (True, 390, "09:35", True), (True, 390, "09:36", False),
                (False, 390, "09:35", True), (False, 390, "09:36", True),
                (True, 5, "09:34", True)):
            data = long_day(Data(D[:2]), D0)
            if not d0_flat:  # a long held to the close reads every row
                long_day(data, D1)
            if rows == 5:
                data.drop(D1, "09:35", "15:59")
            self.recovered(data, D1, time)
            for spec_id in ("A-nb2025", "A-nb2026"):
                s = run_a(data, spec_id, D[:2])["sessions"][1]
                self.assertEqual(s["flags"], [self.FLAG] if flagged else [], (rows, time))

    def test_ic_76_strategy_a_first_test(self):
        # A flat candle ends the day, and the bars of the first test were read.
        for spec_id, level, time, flagged in (
                ("A1-paper.touch", None, "09:35", True), ("A1-exec", "E2", "09:35", True),
                ("A1-exec", "E1", "09:35", False), ("A1-exec", "E0", "09:35", False),
                ("A1-exec", "E0", "09:34", True), ("A1-paper.touch", None, "09:36", False)):
            data = self.recovered(Data([D0]), D0, time)
            s = run_a(data, spec_id, entry_level=level)["sessions"][0]
            self.assertEqual(s["flags"], [self.FLAG] if flagged else [], (spec_id, level, time))
        # Also when a missing bar ends it.
        data = self.recovered(Data([D0]).drop(D0, "09:31", name="G-data"), D0, "09:33")
        self.assertEqual(run_a(data)["sessions"][0]["flags"],
                         ["data_quality_unresolved", self.FLAG])

    def test_ic_76_at_a_decision_and_a_window_not_formed(self):
        # VWAP bar recovered, decision bar unknown: both were read.
        data = self.recovered(history().drop(T, "10:29", name="G-data"), T, "10:15")
        self.assertEqual(at(go(data, "B1-paper"), T)["flags"],
                         ["data_quality_unresolved", self.FLAG])
        # One observation recovered, an older one unknown: no window was formed.
        data = self.recovered(history().drop(DATES[4], "10:29", name="G-data"),
                              DATES[9], "10:29")
        self.assertEqual(at(go(data, "B1-paper"), T)["flags"], ["data_quality_unresolved"])


class InvalidCloseInStrategyB(unittest.TestCase):
    """IC-07 as version 0.3 words it."""
    BAD = ("102", "102.5", "101.5", "103")   # the close is above the high

    def test_ic_07_a_fill_reference(self):  # CHANGED
        data = history().flat(T, "09:59", "15:59", "102").bar(T, "10:01", *self.BAD)
        out = go(data, "B1-exec.code")
        order, = out["orders"]
        self.assertEqual((order["outcome"], order["gap_class"], order["fill_ts"]),
                         ("data_quality_unresolved", "G-data", None))
        self.assertEqual((at(out, T)["flags"], at(out, T)["unpriced_context"], out["trades"]),
                         (["data_quality_unresolved"], ["fill_reference"], []))
        # Recovered like any other G-data gap (IC-08).
        data.recover(T, "10:01", 102, 102, 102, 102)
        out = go(data, "B1-exec.code")
        self.assertEqual(out["orders"][0]["fill_ts"], "10:01:00")
        self.assertIn("recovered_second_source", at(out, T)["flags"])

    def test_ic_07_a_later_bar_of_a_search(self):  # CHANGED
        # Long at 10:01, closed at 11:00.  11:01 is verified empty, 11:02 is bad.
        data = history().flat(T, "09:59", "10:58", "102").flat(T, "10:59", "15:59", "100")
        data.drop(T, "11:01", name="G-notrade")
        out = go(data, "B1-exec.code")
        self.assertEqual(out["trades"][0]["exit_bar"], "11:02")
        data.bar(T, "11:02", "100", "100", "99", "101")
        out = go(data, "B1-exec.code")
        self.assertEqual((out["orders"][1]["outcome"], out["orders"][1]["gap_class"]),
                         ("data_quality_unresolved", "G-notrade"))
        self.assertEqual(out["trades"][0]["exit_bar"], None)

    def test_ic_07_an_open_outside_its_range_is_used(self):
        data = history().flat(T, "09:59", "15:59", "102").bar(T, "10:01", "105", 102, 102, 102)
        self.assertEqual(go(data, "B1-exec.code")["trades"][0]["entry_ref"], 105.0)
        s = at(go(history().bar(T, "09:30", 99, 101, 100, 101), "B1-paper"), T)
        self.assertEqual((s["Oday"], s["unpriced_context"]), (None, ["opening_input"]))

    def test_ic_07_the_scheduled_exit(self):
        data = history().flat(T, "09:59", "15:59", "102").bar(T, "15:59", *self.BAD)
        s = at(go(data, "B1-exec.code"), T)
        self.assertEqual((s["flags"], s["unpriced_context"]),
                         (["data_quality_unresolved"], ["scheduled_exit"]))

    def test_ic_07_strategy_a_makes_no_such_test(self):
        data = long_day(Data([D0]), D0).bar(D0, "09:36", "100", "100", "99.5", "101")
        self.assertEqual(run_a(data)["sessions"][0]["status"], "priced")


class Version03(unittest.TestCase):
    def test_ic_21_a_halt_that_never_ends(self):
        # No bar qualifies; a G-data minute still ends the search.
        rule = {"lifetime_rule": "SG-reopen"}
        for gap, outcome, expiry, flag in (
                (None, "unobservable", "16:00:00", "execution_unobservable"),
                ("G-data", "data_quality_unresolved", "09:37:00", "data_quality_unresolved")):
            data = long_day(Data([D0]), D0).drop(D0, "09:36", "09:40", "G-halt")
            data.halt(D0, "09:35:30", None)
            if gap:
                data.drop(D0, "12:00", name=gap)
            out = run_a(data, overrides=rule)
            order = out["orders"][0]
            self.assertEqual((order["outcome"], order["entry_expiry_ts"],
                              out["sessions"][0]["flags"]), (outcome, expiry, [flag]))

    def test_ic_75_a_certain_zero_left_unpriced(self):
        data = history().flat(T, "09:59", "10:00", "102")
        data.drop(T, "10:01", "15:59", "G-notrade").drop(DATES[9], "10:29", name="G-data")
        for setting in ({"lifetime_rule": "SG-nextbar"}, {"notrade_record": "nextbar_fill"}):
            out = go(data, "B1-exec.code", overrides=setting)
            self.assertEqual((at(out, T)["status"], at(out, T)["unpriced_context"]),
                             ("unpriced", ["band_window"]))

    def test_ic_77_a_failed_closing_order_stops_at_its_decision(self):
        # The search from 11:01 passes the decision of 11:30 and fails at 11:40.
        data = history().flat(T, "09:59", "10:58", "102").flat(T, "10:59", "15:59", "100")
        data.drop(T, "11:01", "11:39", "G-notrade").drop(T, "11:40", name="G-data")
        out = go(data, "B1-exec.code")
        self.assertEqual([(d["tau"], d["action"]) for d in out["decisions"]][-1],
                         ("11:00", "close"))

    def test_ic_78_undefined_band_while_an_order_is_working(self):
        data = history().flat(T, "09:59", "15:59", "102").drop(T, "10:01", "10:35", "G-notrade")
        data.drop(DATES[9], "10:29", name="G-notrade")
        out = go(data, "B1-exec.code", overrides={"lifetime_rule": "SG-nextbar",
                                                  "window_rule": "W-strict"})
        d = at(out, T, "10:30")
        # Neither closed_ nor held_band_undefined.  The carried price keeps its
        # own flag.
        self.assertEqual((d["action"], d["flags"]),
                         ("working", ["band_undefined_market_fact",
                                      "decision_price_carried"]))

    def test_ic_79_fields_a_file_does_not_have(self):
        built = Data([D0]).build()
        for changes, reason in (({"entry_level": "E0"}, "entry_level_not_defined"),
                                ({"margin": {"scenario": "M-1x"}}, "margin_not_defined"),
                                ({"cost": {"scenario": "Gross"}}, "cost_not_defined")):
            for spec_id in ("A1-paper.touch", "A-nb2026", "B1-code-py"):
                self.assertEqual(run(built, spec(spec_id, [D0], **changes)).get("refusal"),
                                 reason)
        ignored = {"lambda_stop": "0", "delays": {"feed": "-1"}}
        self.assertEqual(run(built, spec("B1-paper", [D0], **ignored))["status"], "completed")
        self.assertEqual(run(built, spec("B1-exec.text", [D0], lambda_stop="0"))["status"],
                         "completed")
        for level in ("E0", "E1", "E2"):
            out = run(built, spec("A1-exec", [D0], entry_level=level, lambda_stop="0"))
            self.assertEqual(out.get("refusal"), "delay_condition")

    def test_ic_82_band_audit_at_the_start_of_the_file(self):
        # Day 15 at 10:29; day 2 has no row there, on verified evidence.
        base = code.market().drop(code.DATES[1], "10:29", name="G-notrade")
        row = lambda data: code.go(data, "B1-code-py")["sessions"][14]
        self.assertEqual(row(base)["literal_input_status"], "resolved")
        # Day 1 has no row at that minute: the oldest row held is day 2's.
        data = code.market().drop(code.DATES[0], "10:29", name="G-data")
        self.assertEqual(row(data)["literal_input_status"], "resolved")
        data = code.market().drop(code.DATES[1], "10:29", name="G-data")
        self.assertEqual(row(data)["literal_input_status"], "unresolved")


class Version04(unittest.TestCase):
    def test_ic_24_unpriced_under_an_extended_lifetime(self):
        data = long_day(Data([D0]), D0).drop(D0, "09:36", "15:59", "G-notrade")
        for record, status in (("unpriced", "unpriced"), ("zero_no_fill", "priced")):
            out = run_a(data, overrides={"lifetime_rule": "SG-nextbar",
                                         "notrade_record": record})
            s = out["sessions"][0]
            self.assertEqual((s["status"], s["flags"]), (status, ["entry_expired_no_print"]))
            self.assertEqual(out["orders"][0]["entry_expiry_ts"], "16:00:00")

    def test_ic_41_an_invalid_price_wherever_it_stands(self):  # CHANGED (after the close)
        d = code.DATES[15]
        good = ["101", "101", "101", "101"]
        for time, column, value, status in (
                ("10:15", 0, "0", "unresolved"), ("10:15", 3, "102", "unresolved"),
                ("14:10", 0, "0", "unresolved"), ("14:10", 2, "-1", "unresolved"),
                ("14:10", 3, "102", "unresolved"),      # a close above the high
                ("10:15", 0, "102", "resolved"), ("14:10", 0, "102", "resolved"),
                ("09:30", 0, "102", "unresolved")):     # an open above the high
            data = code.market()
            data.closes[d] = "13:00"
            prices = list(good)
            prices[column] = value
            data.bar(d, time, *prices)
            row = code.by_date(code.go(data, "B1-code-py", last=d))[d]
            self.assertEqual(row["literal_input_status"], status, (time, column, value))

    def test_ic_69_a_notebook_size_that_is_not_a_number(self):
        data = long_day(long_day(Data(D[:2]), D0), D1).bar(D1, "09:32", 99.5, 99.8, "NaN", 99.7)
        data.bar(D1, "09:30", "99.5", "99.8", "NaN", "99.6")
        out = run_a(data, "A-nb2026", D[:2])
        self.assertEqual((out["trades"], out["sessions"][1]["net"]), ([], 0.0))

    def test_ic_83_entry_and_scheduled_exit_at_one_print(self):  # more in test_version06
        # Strategy B, paper: the entry's own close is the last print of the day.
        data = history().flat(T, "09:59", "09:59", "102").drop(T, "10:00", "15:59", "G-notrade")
        trade, = go(data, "B1-paper")["trades"]
        self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["entry_ref"],
                          trade["exit_ref"], trade["exit_type"], trade["exit_class"],
                          trade["flags"]),
                         ("09:59", "09:59", 102.0, 102.0, "scheduled",
                          "conditional_bar_scenario", ["scheduled_exit_carried"]))
        # Strategy A: the open and the close of one bar.
        data = long_day(Data([D0]), D0).bar(D0, "09:35", 100, 101, 100, "100.5")
        data.drop(D0, "09:36", "15:59", "G-notrade")
        trade, = run_a(data, "A1-paper.touch")["trades"]
        self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["entry_ref"],
                          trade["exit_ref"], trade["flags"]),
                         ("09:35", "09:35", 100.0, 100.5,
                          ["carried_through_notrade", "scheduled_exit_carried"]))

    def test_ic_84_touching_halt_records_are_not_joined(self):
        # 10:01 is covered by two records together and by neither alone.
        for records, status in (((("10:00:00", "10:01:30"), ("10:01:30", "10:03:00")),
                                 "unpriced"),
                                ((("10:00:00", "10:02:00"), ("10:02:00", "10:03:00")),
                                 "priced")):
            data = long_day(Data([D0]), D0).drop(D0, "10:00", "10:02", "G-halt")
            for start, end in records:
                data.halt(D0, start, end)
            self.assertEqual(run_a(data)["sessions"][0]["status"], status)

    def test_ic_85_equity_status_on_every_order_row(self):  # CHANGED
        data = long_day(Data(D[:2]), D0).drop(D0, "10:00", name="G-data")
        long_day(data, D1).bar(D1, "09:36", "98.5", "98.6", "98.4", "98.5")  # through the stop
        shown = lambda out: [(o["date"], o["kind"], o["equity_status"]) for o in out["orders"]]
        self.assertEqual(shown(run_a(data, dates=D[:2])),
                         [(D0, "open", "known"), (D1, "open", "unknown"),
                          (D1, "close", "unknown")])
        self.assertEqual({o[2] for o in shown(run_a(data, dates=D[:2],
                                                    overrides={"equity_rule": "fre"}))},
                         {"known"})
        data = history().flat(T, "09:59", "10:58", "102").flat(T, "10:59", "15:59", "98")
        self.assertEqual(shown(go(data, "B1-exec.code")),
                         [(T, "open", "known"), (T, "close", "known"), (T, "open", "known")])

    def refusal(self, spec_id, **changes):
        return run(Data([D0]).build(), spec(spec_id, [D0], **changes)).get("refusal")

    def test_ic_86_grid_levels(self):  # CHANGED
        def cost(scenario, s_in="0.01", s_out="0.01", s_stop="0.01", c="0.0035"):
            return {"scenario": scenario, "s_in": s_in, "s_out": s_out, "s_stop": s_stop, "c": c}
        refused = "cost_not_defined"
        for level in ("0", "0.0025", "0.005", "0.010", "0.015", "0.02", "0.03"):
            self.assertIsNone(self.refusal("A1-exec", cost=cost("Grid", level, level, "0.03")))
            self.assertIsNone(self.refusal("B1-exec.code", cost=cost("Grid", s_stop=level)))
        for changes in ({"s_in": "0.02"}, {"s_in": "0.001", "s_out": "0.001"},
                        {"s_stop": "0.04"}, {"c": "0"}, {"c": "0.001"}):
            self.assertEqual(self.refusal("A1-exec", cost=cost("Grid", **changes)), refused)
            # Version 0.6: the scenario `fixture` is gone from the run (IC-89).
            self.assertEqual(self.refusal("A1-exec", cost=cost("fixture", **changes)), refused)
        # The paper's own commission is a level: 0.0005 in A, 0.0035 in B.
        self.assertIsNone(self.refusal("A2-exec", cost=cost("Grid", c="0.0005")))
        self.assertEqual(self.refusal("B2-exec.text", cost=cost("Grid", c="0.0005")), refused)
        self.assertIsNone(self.refusal("B2-exec.text", cost=cost("Grid", c="0.005")))
        for bad in ("-0.01", "NaN", None):
            self.assertEqual(self.refusal("A1-exec", cost=cost("Grid", s_stop=bad)), refused)
        self.assertEqual(self.refusal("A1-paper.touch", cost=cost("Grid")), refused)

    def test_ic_87_extra_keys_and_margins(self):  # CHANGED
        for margin in ({"scenario": "M-1x", "long": "1"}, {"scenario": "M-1x", "note": "x"},
                       {"scenario": ["M-1x"]}, {}, None,
                       {"scenario": "fixture", "long": "1", "short": "1"}):  # version 0.6
            self.assertEqual(self.refusal("A1-exec", margin=margin), "margin_not_defined")
        four = dict.fromkeys(("s_in", "s_out", "s_stop", "c"), "0")
        for cost in ({"scenario": "Gross", "c": "0"}, dict(four, scenario="S1"),
                     dict(four, scenario="Grid", note="x"), {"scenario": ["S1"]}, {},
                     dict(four, scenario="fixture")):  # version 0.6
            self.assertEqual(self.refusal("B1-exec.text", cost=cost), "cost_not_defined")

    def test_ic_87_dates_of_a_run(self):  # CHANGED
        built = Data(D).build()
        saturday = "2099-01-10"
        for spec_id in ("A1-exec", "B0-paper", "A-nb2026", "B1-code-py"):
            for changes in ({"history_start": saturday}, {"last": saturday}, {"last": None},
                            {"last": "2099-06-01"}, {"history_start": D1, "last": D0,
                                                     "first": D1}):
                with self.assertRaises(InputError):
                    run(built, dict(spec(spec_id, D), **changes))
            run(built, dict(spec(spec_id, D), history_start=D1, first=D1, last=D1))
        for changes in ({"first": saturday}, {"first": D2, "last": D1},
                        {"history_start": D1, "first": D0}):
            with self.assertRaises(InputError):
                run(built, dict(spec("A1-paper.touch", D), **changes))
            # A notebook or a code file has no use for `first`: not checked.
            out = run(built, dict(spec("A-nb2026", D), **changes))
            self.assertEqual(out["status"], "completed")

    def test_ic_88_class_of_a_code_file(self):  # CHANGED
        # A gap on day 3 leaves days 3 and 4 unresolved.  Both are skipped.
        data = code.market().drop(code.DATES[2], "15:59", name="G-data")
        out = code.go(data, "B1-code-py", last=code.DATES[16])
        flagged = [s for s in out["sessions"] if s["flags"]]
        self.assertEqual([s["literal_row"] for s in flagged], ["skipped", "skipped"])
        self.assertEqual(flagged[0]["flags"], ["literal_input_unresolved"])
        self.assertEqual(out["cell"], {"withheld": "F-B12", "class": None})
        # The same gap on a processed day.
        data = code.market().drop(code.DATES[15], "10:15", name="G-data")
        out = code.go(data, "B1-code-py", last=code.DATES[16])
        self.assertEqual(out["cell"]["class"], "incomplete")


class CellFigures(unittest.TestCase):
    NONE = dict.fromkeys(("total_return", "ann_return", "mean_ret", "mean_ret_252",
                          "ann_vol", "sharpe", "max_drawdown"))

    def test_ic_67_no_evaluated_session(self):  # CHANGED
        cell = go(history(), "B0-paper", first=DATES[0], last=DATES[3])["cell"]
        self.assertEqual((cell["n_sessions"], cell["n_warmup"], cell["class"],
                          cell["headline"], cell["descriptive"], cell["or_low"]),
                         (0, 4, None, None, None, None))

    def test_ic_67_nothing_to_describe_and_drawdown(self):
        data = long_day(Data([D0]), D0).drop(D0, "10:00", name="G-data")
        cell = run_a(data)["cell"]
        self.assertEqual((cell["class"], cell["headline"], cell["or_low"], cell["or_high"]),
                         ("incomplete", None, None, None))
        self.assertEqual(cell["descriptive"], dict(self.NONE, n=0, of=1))
        # Stopped out at 99 with 250 shares: 1% lost, from the starting peak.
        data = long_day(Data([D0]), D0).bar(D0, "10:00", 99, 99, 99, 99)
        self.assertAlmostEqual(run_a(data)["cell"]["headline"]["max_drawdown"], 0.01)

    def test_ic_73_the_range_stops_at_the_first_unpriced_session(self):
        # D0 gains 1% (250 shares, 100 to 101), D1 is unknown, D2 is a flat candle.
        data = long_day(Data(D), D0).flat(D0, "15:59", "15:59", "101")
        long_day(data, D1).drop(D1, "10:00", name="G-data")
        cell = run_a(data, dates=D)["cell"]
        self.assertEqual((cell["n_priced"], cell["descriptive"]["n"]), (2, 1))
        # The zero of D2 is not the low: both scenarios give D1 the 1% of D0.
        for key in ("or_low", "or_high"):
            self.assertAlmostEqual(cell[key]["total_return"], 1.01 ** 2 - 1)


class CodeFiles(unittest.TestCase):
    def test_ic_68_zero_volatility(self):
        data = code.market()
        for d in code.DATES:
            data.bar(d, "15:59", 101, 101, 100, 100)
        for spec_id in ("B2-code-py", "B2-code-matlab"):
            row = code.go(data, spec_id)["sessions"][17]
            self.assertEqual((row["spy_dvol"], row["shares"]), (0.0, 4000))

    def test_ic_69_not_a_number_in_a_kept_row(self):  # CHANGED (row after the close)
        d = code.DATES[15]
        for time in ("10:15", "14:10"):  # the second lies after an early close
            for column in range(4):
                data = code.market()
                data.closes[d] = "13:00"
                prices = ["101"] * 4
                prices[column] = "NaN"
                data.bar(d, time, *prices)
                for spec_id in ("B1-code-py", "B1-code-matlab"):
                    row = code.by_date(code.go(data, spec_id, last=d))[d]
                    self.assertEqual((row["literal_input_status"], row["flags"]),
                                     ("unresolved", ["literal_input_unresolved"]))
        # The first day of the file has no status.
        data = code.market().bar(code.DATES[0], "10:15", 101, 101, 101, "NaN")
        self.assertIsNone(code.go(data, "B1-code-py")["sessions"][0]["literal_input_status"])

    def test_ic_70_a_day_the_calendar_does_not_list(self):
        extra = code.DATES[16]
        data = code.signal_day(code.market(), extra)
        data.dates.remove(extra)
        out = code.go(data, "B1-code-py")
        self.assertNotIn(extra, code.by_date(out))
        self.assertEqual([t["date"] for t in out["trades"]], [extra])
        self.assertEqual(len([x for x in out["decisions"] if x["date"] == extra]), 12)
        after = code.by_date(out)[code.DATES[17]]
        self.assertAlmostEqual(after["aum_read"], 100000 + out["trades"][0]["net"])
        # The same in a notebook file.
        data = long_day(long_day(long_day(Data(D), D0), D1), D2)
        data.dates.remove(D1)
        out = run_a(data, "A-nb2026", (D0, D2))
        self.assertEqual([s["date"] for s in out["sessions"]], [D0, D2])
        self.assertEqual([t["date"] for t in out["trades"]], [D1, D2])


class Conflicts(unittest.TestCase):
    """Section 15: each conflict as the text says it is built."""

    def test_ic_71_above_the_band_and_exactly_on_vwap(self):
        data = history().bar(T, "09:30", 100, 104, 100, 102).flat(T, "09:31", "09:59", "102")
        for spec_id, action in (("B0-paper", "open_long"), ("B1-paper", "open_long"),
                                ("B1-exec.text", "open_long"), ("B1-exec.code", "none")):
            d = at(go(data, spec_id), T, "10:00")
            self.assertEqual((d["p"], d["UB"], d["action"]), (102.0, 101.0, action))
            if spec_id != "B0-paper":
                self.assertEqual(d["vwap"], 102.0)

    def test_ic_72_flat_candle_and_a_data_gap_at_0935(self):
        data = Data([D0]).drop(D0, "09:35", name="G-data")  # flat at 100: d = 0
        unpriced = ("unpriced", None, ["data_quality_unresolved"])
        for spec_id, changes, expected in (
                ("A1-paper.touch", {}, unpriced), ("A1-exec", {"entry_level": "E2"}, unpriced),
                ("A1-exec", {"entry_level": "E1"}, ("priced", 0, []))):
            s = run_a(data, spec_id, **changes)["sessions"][0]
            self.assertEqual((s["status"], s["direction"], s["flags"]), expected)

    def test_ic_74_a_long_lambda_stop_is_accepted(self):
        data = long_day(Data([D0]), D0).bar(D0, "09:36", "98.5", "98.6", "98.4", "98.5")
        out = run_a(data, lambda_stop="120")
        closing = out["orders"][1]
        self.assertEqual((closing["order_live_ts"], closing["fill_ref_bar_start_ts"],
                          closing["fill_ts"]), ("09:38:00", "09:37:00", "09:37:00"))


if __name__ == "__main__":
    unittest.main()
