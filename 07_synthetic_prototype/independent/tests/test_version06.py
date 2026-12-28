"""Version 0.6: test inputs (IC-89), reported figures (IC-90) and the exits in the
entry's own bar (IC-83).  Expected figures are worked by hand from the text."""

import copy
import itertools
import unittest
from fractions import Fraction

from independent import run
from independent.cell import figures
from independent.config import SPEC_IDS, load_spec
from independent.tests import test_code_files as code
from independent.tests.synth import Data, hhmm, mins, run_tested, spec, weekdays
from independent.tests.test_a import D, D0, D1, D2, long_day, short_day
from independent.tests.test_b import DATES, T, T2, at, go, history
from independent.tests.test_conventions import run_a

EXEC = tuple(s for s in SPEC_IDS if "-exec" in s)
FLAT = Data(weekdays(2)).build()
FD = weekdays(2)
FOUR = {"s_in": "0.01", "s_out": "0.02", "s_stop": "0.03", "c": "0.005"}
CAP = {"long": "4", "short": "3"}

IDEAL_A = "idealised:zero_latency_next_print"
IDEAL_B = "idealised:same_print_as_decision"
PROXY = "next_bar_open_proxy"
CONDITIONAL = "conditional_bar_scenario"


class TestInputs(unittest.TestCase):
    """IC-89."""

    def out(self, spec_id, test_inputs, **changes):
        return run(FLAT, spec(spec_id, FD, **changes), test_inputs=test_inputs)

    def refused(self, spec_id, test_inputs, **changes):
        out = self.out(spec_id, test_inputs, **changes)
        if out["status"] == "completed":
            return None
        self.assertEqual(set(out), {"label", "status", "refusal", "settings", "test_inputs"})
        self.assertEqual(out["test_inputs"], test_inputs)
        return out["refusal"]

    def test_starting_capital_in_every_file(self):
        for spec_id in SPEC_IDS:
            for text, value in (("1234.5", 1234.5), ("0", 0.0)):
                out = self.out(spec_id, {"A_0": text})
                self.assertEqual(out["status"], "completed", spec_id)
                self.assertEqual(out["test_inputs"], {"A_0": text})
                first = out["sessions"][0]
                self.assertEqual(first["A"] if "status" in first else first["aum"], value)

    def test_starting_capital_sets_the_size(self):
        data = long_day(Data([D0]), D0)
        for capital, shares in (("25000", 250), ("10000", 100), ("199.99", 1)):
            trade, = run_a(data, test_inputs={"A_0": capital})["trades"]
            self.assertEqual(trade["shares"], shares)
        # In a `fre` run it is A_ref, in every session.
        data = long_day(long_day(Data(D[:2]), D0).flat(D0, "15:59", "15:59", "101"), D1)
        out = run_a(data, dates=D[:2], test_inputs={"A_0": "10000"},
                    overrides={"equity_rule": "fre"})
        self.assertEqual([s["A"] for s in out["sessions"]], [10000.0, 10000.0])

    def test_target_multiple_is_strict_and_for_one_file(self):
        for low_high, exit_type in ((repr(100.0 * (1 + 2.5 * abs(99.0 / 100.0 - 1))),
                                     "scheduled"), ("102.6", "target")):
            data = long_day(long_day(Data(D[:2]), D0), D1)
            data.bar(D1, "10:00", "101", low_high, "101", "101")
            out = run_a(data, "A-nb2025", D[:2], test_inputs={"target_R": "2.5"})
            trade, = out["trades"]
            self.assertEqual((trade["target"], trade["exit_type"]),
                             (100.0 * (1 + 2.5 * abs(99.0 / 100.0 - 1)), exit_type))
            self.assertEqual(out["settings"], {"target_R": "inf"})  # those of the run
        for spec_id in SPEC_IDS:
            tested = {"target_R": "10"}
            changes = {}
            self.assertEqual(self.refused(spec_id, tested, **changes),
                             None if spec_id == "A-nb2025" else "test_input_not_defined")

    def test_caps_and_costs_are_for_exec_files(self):
        for spec_id in SPEC_IDS:
            is_exec = spec_id in EXEC
            expected = None if is_exec else "test_input_not_defined"
            self.assertEqual(self.refused(spec_id, {"cap": CAP}, margin=None), expected)
            self.assertEqual(self.refused(spec_id, {"cost": FOUR}, cost=None), expected)
            self.assertEqual(self.refused(spec_id, {"cap": CAP, "cost": FOUR, "A_0": "1"},
                                          margin=None, cost=None), expected)

    def test_caps_by_side(self):
        tested = {"cap": {"long": "0.5", "short": "0.25"}}
        # P_ref = 100 and A = 25000: 125 long, 62 short.
        self.assertEqual(run_a(long_day(Data([D0]), D0), test_inputs=tested)
                         ["trades"][0]["shares"], 125)
        self.assertEqual(run_a(short_day(Data([D0]), D0), test_inputs=tested)
                         ["trades"][0]["shares"], 62)
        # B2: Oday = 100, zero volatility, so the cap alone: 500 and 250 of 100000.
        data = history().flat(T2, "09:59", "10:58", "102").flat(T2, "10:59", "15:59", "98")
        out = go(data, "B2-exec.code", first=T2, last=T2, test_inputs=tested)
        self.assertEqual([(t["side"], t["shares"]) for t in out["trades"]],
                         [(1, 500), (-1, 250)])

    def test_four_costs_reach_their_places(self):
        # D0 leaves at the close, D1 at the stop.
        data = long_day(Data(D[:2]), D0)
        long_day(data, D1).bar(D1, "10:00", 99, 99, 99, 99)
        tested = {"cost": {"s_in": "0.1", "s_out": "0.02", "s_stop": "0.003", "c": "0.0004"}}
        out = run_a(data, dates=D[:2], test_inputs=tested)
        self.assertEqual([(t["entry_price"], t["exit_price"]) for t in out["trades"]],
                         [(100.1, 99.98), (100.1, 98.997)])
        self.assertAlmostEqual(out["trades"][0]["result_per_share"], -0.12 - 0.0008)

    def test_the_same_figures_as_the_scenarios(self):
        """A cap or a cost equal to a scenario's gives that scenario's output."""
        data = history().flat(T, "10:29", "10:29", "102").flat(T, "11:59", "11:59", "98")
        plain = go(data, "B1-exec.text", cost={"scenario": "S1"})
        tested = go(data, "B1-exec.text", test_inputs={
            "cap": {"long": "4.00", "short": "3.33"},
            "cost": {"s_in": "0.01", "s_out": "0.01", "s_stop": "0.01", "c": "0.0035"}})
        self.assertGreater(len(plain["trades"]), 0)
        self.assertIsNone(plain["test_inputs"])
        for key in ("settings", "sessions", "trades", "decisions", "orders", "cell"):
            self.assertEqual(plain[key], tested[key])
        self.assertIsNone(tested["run"]["margin"])

    def test_values_outside_the_bounds(self):
        for value in ("0", "-1", "inf", "Infinity", float("inf"), "NaN", "ten", "", None,
                      True, ["10"]):  # `inf` is the file's own value and no decimal
            self.assertEqual(self.refused("A-nb2025", {"target_R": value}),
                             "test_input_not_defined", value)
        for value in ("-0.01", "inf", "NaN", "much", None, {}):
            self.assertEqual(self.refused("B0-paper", {"A_0": value}),
                             "test_input_not_defined", value)
        for value in ({"long": "1"}, {"long": "1", "short": "0"}, {"long": "-1", "short": "1"},
                      {"long": "NaN", "short": "1"}, {"long": "1", "short": "1", "x": "1"},
                      {"scenario": "M-1x"}, "4", None):
            self.assertEqual(self.refused("A1-exec", {"cap": value}, margin=None),
                             "test_input_not_defined", value)
        for value in (dict(FOUR, s_in="-0.01"), dict(FOUR, c="NaN"), dict(FOUR, x="0"),
                      {"s_in": "0"}, dict(FOUR, scenario="Grid"), "0", None):
            self.assertEqual(self.refused("A1-exec", {"cost": value}, cost=None),
                             "test_input_not_defined", value)
        self.assertIsNone(self.refused("A1-exec", {"cost": dict.fromkeys(FOUR, "0")}, cost=None))

    def test_other_keys_and_other_shapes(self):
        for tested in ({"risk_fraction": "0.02"}, {"A_0": "1", "tick": "0.01"},
                       {"margin": CAP}, [], "A_0", 5):
            self.assertEqual(self.refused("A1-exec", tested), "test_input_not_defined")

    def test_every_number_is_a_decimal_string(self):
        """The same value is taken as a string and refused as a JSON number."""
        cases = [("A-nb2025", "target_R", None, "10"), ("A1-exec", "A_0", None, "1000")]
        cases += [("A1-exec", "cap", CAP, key) for key in CAP]
        cases += [("A1-exec", "cost", FOUR, key) for key in FOUR]
        for spec_id, name, whole, part in cases:
            for wrong in (int, float):
                if whole is None:
                    good, bad = {name: part}, {name: wrong(part)}
                else:
                    good = {name: dict(whole, **{part: "1"})}
                    bad = {name: dict(whole, **{part: wrong("1")})}
                emptied = {"margin": None} if name == "cap" else (
                    {"cost": None} if name == "cost" else {})
                self.assertIsNone(self.refused(spec_id, good, **emptied))
                self.assertEqual(self.refused(spec_id, bad, **emptied),
                                 "test_input_not_defined", bad)

    def test_an_empty_object_is_the_same_as_none(self):
        data = long_day(Data([D0]), D0)
        for spec_id in SPEC_IDS:
            for the_run in (spec(spec_id, FD), spec(spec_id, FD, overrides={"A_0": "1"}),
                            dict(spec(spec_id, FD), colour=1)):
                self.assertEqual(run(FLAT, the_run, {}), run(FLAT, the_run))  # shown as null
        self.assertEqual(run_a(data, test_inputs={}), run_a(data))
        # An empty object one level down is a cap without its two numbers.
        self.assertEqual(self.refused("A1-exec", {"cap": {}}, margin=None),
                         "test_input_not_defined")

    def test_settings_of_a_refused_run(self):
        """INTERFACE §2: the file's own values, before any override, whatever the
        reason; null for an unknown spec ID."""
        changed = {"overrides": {"lifetime_rule": "SG-reopen", "equity_rule": "fre"}}
        own = {name: entry["value"] for name, entry in load_spec("A1-exec")["settings"].items()}
        self.assertEqual((own["lifetime_rule"], own["equity_rule"]), ("F-AX3", "compound"))
        for changes, tested, reason in (
                ({"colour": 1}, None, "unknown_field"),
                ({}, {"x": "1"}, "test_input_not_defined"),
                ({"overrides": dict(changed["overrides"], x="y")}, None, "setting_not_defined"),
                ({"entry_level": "E9"}, None, "entry_level_not_defined"),
                ({"delays": None}, None, "delay_condition"),
                ({"lambda_stop": "0"}, None, "delay_condition"),
                ({"margin": None}, None, "margin_not_defined"),
                ({"cost": None}, None, "cost_not_defined")):
            out = run(FLAT, spec("A1-exec", FD, **dict(changed, **changes)), tested)
            self.assertEqual((out["refusal"], out["settings"], out["test_inputs"]),
                             (reason, own, tested))
        for spec_id in ("B1-paper", "A-nb2025", "B2-code-py"):  # files without the field
            own = {name: entry["value"]
                   for name, entry in load_spec(spec_id)["settings"].items()}
            for changes in ({"entry_level": "E0"}, {"margin": {"scenario": "M-1x"}},
                            {"cost": {"scenario": "Gross"}}):
                self.assertEqual(run(FLAT, spec(spec_id, FD, **changes))["settings"], own)
        out = run(FLAT, spec("C1", FD, **changed), {"x": "1"})
        self.assertEqual((out["refusal"], out["settings"], out["test_inputs"]),
                         ("unknown_spec", None, {"x": "1"}))
        # A completed run shows its own settings.
        out = run(FLAT, spec("A1-exec", FD, **changed))
        self.assertEqual(out["settings"]["lifetime_rule"], "SG-reopen")

    def test_a_run_that_also_sets_the_field(self):
        for spec_id, tested, changes in (
                ("A1-exec", {"cap": CAP}, {"margin": {"scenario": "M-1x"}}),
                ("A1-exec", {"cost": FOUR}, {"cost": {"scenario": "Gross"}}),
                ("A-nb2025", {"target_R": "10"}, {"overrides": {"target_R": "inf"}}),
                ("B0-paper", {"A_0": "5"}, {"overrides": {"A_0": "5"}})):
            self.assertEqual(self.refused(spec_id, tested, **changes),
                             "test_input_not_defined")
        # A field that no test input replaces is still tested.
        self.assertEqual(self.refused("A1-exec", {"cap": CAP}, margin=None, cost=None),
                         "cost_not_defined")
        self.assertEqual(self.refused("A1-exec", {"cost": FOUR}, margin=None, cost=None),
                         "margin_not_defined")

    def test_which_field_a_test_input_replaces(self):
        """`cost` and `margin` at anything but null; the same key in `overrides`
        at any value."""
        for value in ({"scenario": "Gross"}, {}, "", False, 0):
            self.assertEqual(self.refused("A1-exec", {"cost": FOUR}, cost=value),
                             "test_input_not_defined")
            self.assertEqual(self.refused("A1-exec", {"cap": CAP}, margin=value),
                             "test_input_not_defined")
        for value in ("inf", "10", "2", None):
            self.assertEqual(self.refused("A-nb2025", {"target_R": "10"},
                                          overrides={"target_R": value}),
                             "test_input_not_defined")
        for value in ("25000", "1", None):
            self.assertEqual(self.refused("A1-exec", {"A_0": "1"}, overrides={"A_0": value}),
                             "test_input_not_defined")
        # Another test input replaces nothing there: the ordinary rule holds.
        self.assertIsNone(self.refused("A-nb2025", {"A_0": "1"}, overrides={"target_R": "inf"}))
        self.assertEqual(self.refused("A-nb2025", {"A_0": "1"}, overrides={"target_R": "10"}),
                         "setting_not_defined")
        self.assertEqual(self.refused("A-nb2025", {"target_R": "10"}, overrides={"A_0": "1"}),
                         "setting_not_defined")

    def test_the_files_own_target_changes_nothing(self):
        data = long_day(long_day(Data(D[:2]), D0), D1).bar(D1, "10:00", 105, 115, 105, 112)
        for spec_id, value in (("A-nb2025", "inf"), ("A-nb2026", "10")):
            plain = run_a(data, spec_id, D[:2])
            named = run_a(data, spec_id, D[:2], overrides={"target_R": value})
            for key in ("settings", "sessions", "trades"):
                self.assertEqual(plain[key], named[key])
            self.assertEqual(named["settings"], {"target_R": value})

    def test_order_of_the_refusals(self):
        bad = {"nothing": "1"}
        self.assertEqual(self.refused("C1", bad), "unknown_spec")
        self.assertEqual(self.refused("A1-exec", bad, colour=1), "unknown_field")
        self.assertEqual(self.refused("A1-exec", bad, overrides={"x": "y"}, entry_level="E9"),
                         "test_input_not_defined")
        self.assertEqual(self.refused("A1-exec", {"A_0": "1"}, overrides={"x": "y"},
                                      entry_level="E9"), "setting_not_defined")
        # IC-87: refused before the data and the dates are looked at.
        out = run({}, spec("A1-exec", FD, last="2099-01-10"), test_inputs=bad)
        self.assertEqual(out["refusal"], "test_input_not_defined")

    def test_an_ordinary_run_cannot_carry_one(self):
        for spec_id in SPEC_IDS:
            inside = dict(spec(spec_id, FD), test_inputs={"A_0": "1"})
            self.assertEqual(run(FLAT, inside)["refusal"], "unknown_field")
            # The file's own value of a setting it has is accepted, no other.
            own = {"A-nb2025": "inf", "A-nb2026": "10"}.get(spec_id)
            for name, value in (("A_0", "25000"), ("A_0", "100000"), ("A_0", "0"),
                                ("target_R", "10"), ("target_R", "inf"), ("target_R", "2")):
                expected = "setting_not_defined"
                if name == "target_R" and value == own:
                    expected = None
                self.assertEqual(self.refused(spec_id, None, overrides={name: value}),
                                 expected, (spec_id, name, value))
        for spec_id in EXEC:
            for margin in ({"scenario": "fixture"}, dict(CAP, scenario="fixture"),
                           {"scenario": "M-paper"}):
                self.assertEqual(self.refused(spec_id, None, margin=margin),
                                 "margin_not_defined")
            self.assertEqual(self.refused(spec_id, None, cost=dict(FOUR, scenario="fixture")),
                             "cost_not_defined")

    def test_shown_and_not_modified(self):
        tested = {"cap": dict(CAP), "cost": dict(FOUR), "A_0": "5000"}
        the_run = spec("A1-exec", FD, margin=None, cost=None)
        kept = copy.deepcopy((tested, the_run))
        out = run(FLAT, the_run, tested)
        self.assertEqual((tested, the_run), kept)
        self.assertEqual(out["test_inputs"], tested)
        self.assertIsNot(out["test_inputs"], tested)
        self.assertEqual(out["run"], the_run)
        self.assertNotIn("A_0", out["settings"])
        self.assertIsNone(run(FLAT, spec("A1-exec", FD))["test_inputs"])


class ReportedFigures(unittest.TestCase):
    """IC-90."""

    def test_account_risk(self):
        # N = 250.  Filled at 100.4 with S = 99: 250·(1.4 + 0.01 + 0.03 + 0.01)/25000.
        data = long_day(Data([D0]), D0).bar(D0, "09:36", "100.4", "100.4", "100", "100")
        trade, = run_a(data, test_inputs={"cost": FOUR})["trades"]
        self.assertAlmostEqual(trade["account_risk"], 250 * 1.45 / 25000, places=15)
        # A stop at its level loses exactly that share of A.
        data.bar(D0, "10:00", 100, 100, 99, 99)
        out = run_a(data, test_inputs={"cost": FOUR})
        self.assertEqual(out["trades"][0]["stop_exit_ref"], "resting_level")
        self.assertAlmostEqual(out["sessions"][0]["ret"], -out["trades"][0]["account_risk"],
                               places=15)
        # A short: S = 101, filled at 99.8.
        data = short_day(Data([D0]), D0).bar(D0, "09:36", "99.8", "100", "99.8", "100")
        trade, = run_a(data, test_inputs={"cost": FOUR})["trades"]
        self.assertAlmostEqual(trade["account_risk"], 250 * 1.25 / 25000, places=15)

    def test_account_risk_beyond_the_stop_and_without_an_exit(self):
        # Filled at 98.9: R_real = -0.1 in the same expression.
        data = long_day(Data([D0]), D0).bar(D0, "09:36", "98.9", "99.4", "98.2", "99.3")
        trade, = run_a(data, test_inputs={"cost": FOUR})["trades"]
        self.assertEqual(trade["exit_type"], "through_stop")
        self.assertAlmostEqual(trade["account_risk"], 250 * -0.05 / 25000, places=15)
        # A position that is never priced out has it; with unknown N or A there is none.
        data = long_day(long_day(Data(D[:2]), D0), D1).drop(D0, "10:00", name="G-data")
        risks = lambda **c: [t["account_risk"] for t in run_a(data, dates=D[:2], **c)["trades"]]
        self.assertEqual(risks(), [0.01, None])
        self.assertEqual(risks(overrides={"equity_rule": "fre"}), [0.01, 0.01])

    def test_participation(self):
        def volumes(data, date, **by_time):
            for time, v in by_time.items():
                data.bars[date][mins(time[1:].replace("_", ":"))][4] = v
            return data
        shown = lambda t: (t["entry_participation"], t["exit_participation"])
        # Strategy A, 250 shares: the fill bar, then the bar that prices the exit.
        base = lambda: volumes(long_day(Data([D0]), D0), D0, t09_36=5000, t15_59=800)
        self.assertEqual(shown(run_a(base())["trades"][0]), (0.05, 0.3125))
        data = volumes(base().bar(D0, "10:00", 100, 100, 99, 99), D0, t10_00=400)
        self.assertEqual(shown(run_a(data)["trades"][0]), (0.05, 0.625))   # stop
        data = volumes(base().bar(D0, "10:00", 100, 120, 100, 110), D0, t10_00=100)
        self.assertEqual(shown(run_a(data)["trades"][0]), (0.05, 2.5))     # target
        data = base().bar(D0, "09:36", "98.9", "99.4", "98.2", "99.3", 1250)
        volumes(data, D0, t09_37=125)
        self.assertEqual(shown(run_a(data)["trades"][0]), (0.2, 2.0))      # through the stop
        data = volumes(base().drop(D0, "15:59", name="G-notrade"), D0, t15_58=200)
        self.assertEqual(shown(run_a(data)["trades"][0]), (0.05, 1.25))    # carried
        data = base().drop(D0, "10:00", name="G-data")
        self.assertEqual(shown(run_a(data)["trades"][0]), (0.05, None))    # no exit
        # Unknown shares: neither, although the exit is there.
        data = long_day(long_day(Data(D[:2]), D0), D1).drop(D0, "10:00", name="G-data")
        trade = run_a(data, dates=D[:2])["trades"][1]
        self.assertEqual((trade["exit_bar"], shown(trade)), ("15:59", (None, None)))
        # Strategy B, 1000 shares: entry 10:31, reversal 12:01, close 15:59.
        data = history().flat(T, "10:29", "11:58", "102").flat(T, "11:59", "15:59", "98")
        volumes(data, T, t10_31=4000, t12_01=500, t15_59=8000)
        out = go(data, "B1-exec.text")
        self.assertEqual([shown(t) for t in out["trades"]], [(0.25, 2.0), (2.0, 0.125)])
        self.assertEqual({t["account_risk"] for t in out["trades"]}, {None})

    def test_null_in_every_other_file(self):
        names = ("account_risk", "entry_participation", "exit_participation")
        trades = [t for s in ("A1-paper.touch", "A-nb2025", "A-nb2026")
                  for t in run_a(long_day(long_day(Data(D[:2]), D0), D1), s, D[:2])["trades"]]
        data = history().flat(T, "10:29", "10:29", "102")
        trades += go(data, "B1-paper")["trades"]
        coded = code.signal_day(code.market(), code.DATES[16])
        trades += code.go(coded, "B1-code-py")["trades"]
        self.assertGreaterEqual(len(trades), 5)
        for trade in trades:
            self.assertEqual([trade[name] for name in names], [None] * 3)

    def count(self, data, spec_id="B1-paper", **changes):
        return go(data, spec_id, **changes)["cell"]["band_vwap"]

    def test_band_vwap(self):
        named = lambda above, below: {"above_band_below_vwap": above,
                                      "below_band_above_vwap": below}
        # 28 bars at 110, then 102 to the close: above the band of 101 and below
        # VWAP at all twelve decisions, while the position alternates.
        above = lambda: history().flat(T, "09:31", "09:58", "110").flat(
            T, "09:59", "15:58", "102")
        for spec_id in ("B1-paper", "B1-exec.text"):
            self.assertEqual(self.count(above(), spec_id), named(12, 0))
        below = history().flat(T, "09:31", "09:58", "90").flat(T, "09:59", "15:58", "98")
        self.assertEqual(self.count(below), named(0, 12))
        two = above().flat(T2, "09:31", "09:58", "90").flat(T2, "09:59", "15:58", "98")
        self.assertEqual(self.count(two, last=T2), named(12, 12))  # the whole cell
        for spec_id in ("B0-paper", "B1-exec.code", "B2-exec.code"):
            self.assertIsNone(self.count(above(), spec_id))
        self.assertIsNone(run_a(long_day(Data([D0]), D0))["cell"]["band_vwap"])
        # Exactly on VWAP, or on the band: neither.
        on_vwap = history().bar(T, "09:30", 100, 104, 100, 102).flat(T, "09:31", "15:58", "102")
        self.assertEqual(self.count(on_vwap), named(0, 0))
        on_band = history().flat(T, "09:31", "09:58", "110")
        self.assertEqual(self.count(on_band), named(0, 0))

    def test_band_vwap_counts_recorded_decisions_with_figures(self):
        def data():
            return history().flat(T, "09:31", "09:58", "110").flat(T, "09:59", "15:58", "102")
        # Unpriced: 10:00 to 11:30 have figures, 12:00 is unresolved, then nothing.
        out = go(data().drop(T, "11:45", name="G-data"), "B1-paper")
        self.assertEqual((out["sessions"][0]["status"], len(out["decisions"]),
                          out["cell"]["band_vwap"]["above_band_below_vwap"]),
                         ("unpriced", 5, 4))
        # No band at 11:00 under W-strict: no figures, so eleven.
        gap = data().drop(DATES[9], "10:59", name="G-notrade")
        self.assertEqual(self.count(gap, overrides={"window_rule": "W-strict"})
                         ["above_band_below_vwap"], 11)
        # An order still working at 10:30 changes nothing in the count.
        out = go(data().drop(T, "10:01", "10:40", "G-notrade"), "B1-exec.text",
                 overrides={"lifetime_rule": "SG-nextbar"})
        self.assertEqual(out["decisions"][1]["action"], "working")
        self.assertEqual(out["cell"]["band_vwap"]["above_band_below_vwap"], 12)
        # Warm-up sessions have no decision.
        cell = go(data(), "B1-paper", first=DATES[0], last=DATES[3])["cell"]
        self.assertEqual((set(cell["band_vwap"].values()), cell["flag_sessions"]), ({0}, {}))

    def test_flag_sessions(self):
        # D0 and D2: entry at the stop.  D1: two verified minutes, one session.
        data = long_day(long_day(long_day(Data(D), D0, "99"), D1), D2, "98")
        data.drop(D1, "10:00", name="G-notrade").drop(D1, "11:00", name="G-notrade")
        cell = run_a(data, "A1-paper.touch", D)["cell"]
        self.assertEqual(cell["flag_sessions"],
                         {"carried_through_notrade": 1, "no_order_zero_risk": 2})
        # Twelve decisions carry the flag, in one session.
        data = history().flat(T, "09:59", "15:58", "102")
        out = go(data, "B1-exec.code", test_inputs={"A_0": "50"})
        self.assertEqual(sum("no_order_zero_size" in d["flags"] for d in out["decisions"]), 12)
        self.assertEqual(out["cell"]["flag_sessions"], {"no_order_zero_size": 1})
        # Unpriced sessions count too.
        data = long_day(long_day(Data(D[:2]), D0), D1).drop(D0, "10:00", name="G-data")
        self.assertEqual(run_a(data, dates=D[:2])["cell"]["flag_sessions"],
                         {"data_quality_unresolved": 1, "equity_unknown": 1,
                          "scheduled_exit_approx": 1})
        self.assertEqual(run_a(Data([D0]))["cell"]["flag_sessions"], {})

    def test_annual_figures(self):
        # D0 gains 1% (250 shares, 100 to 101); D1 is a flat candle.
        data = long_day(Data(D[:2]), D0).flat(D0, "15:59", "15:59", "101")
        head = run_a(data, dates=D[:2])["cell"]["headline"]
        self.assertAlmostEqual(head["total_return"], 0.01, places=15)
        self.assertAlmostEqual(head["ann_return"], 1.01 ** 126 - 1, places=11)  # 252 / 2
        self.assertAlmostEqual(head["mean_ret_252"], 1.26, places=12)
        head = run_a(data, dates=D[:2], overrides={"equity_rule": "fre"})["cell"]["headline"]
        self.assertIsNone(head["ann_return"])
        self.assertAlmostEqual(head["mean_ret_252"], 1.26, places=12)
        # One session is enough for both.
        head = run_a(data)["cell"]["headline"]
        self.assertAlmostEqual(head["ann_return"], 1.01 ** 252 - 1, places=10)
        self.assertIsNone(head["ann_vol"])

    def test_annual_figures_of_an_incomplete_cell(self):
        # D0 +1%, D1 unpriced, D2 a flat candle: n is 1 in the description, and 3
        # in both scenarios, whose total is 1.01² - 1.
        data = long_day(Data(D), D0).flat(D0, "15:59", "15:59", "101")
        long_day(data, D1).drop(D1, "10:00", name="G-data")
        cell = run_a(data, dates=D)["cell"]
        self.assertAlmostEqual(cell["descriptive"]["ann_return"], 1.01 ** 252 - 1, places=10)
        self.assertAlmostEqual(cell["descriptive"]["mean_ret_252"], 2.52, places=12)
        for key in ("or_low", "or_high"):
            self.assertAlmostEqual(cell[key]["ann_return"], 1.01 ** (2 * 252 / 3) - 1, places=10)
            self.assertAlmostEqual(cell[key]["mean_ret_252"], 1.68, places=12)

    def test_annual_return_after_a_total_loss(self):
        self.assertIsNone(figures([Fraction(-1)], False)["ann_return"])
        self.assertIsNone(figures([Fraction(-3, 2), Fraction(0)], False)["ann_return"])
        # Too large for a double: 16.7 to the power 252 is 1.3e308, 16.8 is 6e308.
        self.assertAlmostEqual(figures([Fraction("15.7")], False)["ann_return"] / 16.7 ** 252,
                               1, places=9)
        for ret in (Fraction("15.8"), Fraction(100)):
            got = figures([ret], False)
            self.assertIsNone(got["ann_return"])
            self.assertEqual((got["total_return"], got["mean_ret_252"]),
                             (float(ret), float(ret * 252)))
        # 25 shares at A = 250 and a stop filled at 50: more than the capital.
        data = long_day(Data([D0]), D0, low="99.9")
        data.bar(D0, "09:30", "99.95", "100", "99.9", "99.95")
        for t in ("09:31", "09:32", "09:33", "09:34"):
            data.bar(D0, t, "99.95", "100", "99.9", "100")
        data.bar(D0, "10:00", 50, 50, 50, 50)
        head = run_a(data, test_inputs={"A_0": "250", "cap": {"long": "40", "short": "40"}}
                     )["cell"]["headline"]
        self.assertAlmostEqual(head["total_return"], -5.0)
        self.assertIsNone(head["ann_return"])
        self.assertAlmostEqual(head["mean_ret_252"], -1260.0)


# -- IC-83 -------------------------------------------------------------------

LIFETIMES = ("F-AX3", "SG-reopen", "SG-nextbar")
RECORDS = ("zero_no_fill", "nextbar_fill", "unpriced")
CLASSES = ("G-notrade", "G-halt", "G-data", None)
RULES = [{"lifetime_rule": a, "notrade_record": b}
         for a, b in itertools.product(LIFETIMES, RECORDS)]


def after(time, n=1):
    return hhmm(mins(time) + n)


def gap(data, date, start, end, name):
    """Minutes start..end missing with one class, and the halt record that
    G-halt needs."""
    data.drop(date, start, end, name)
    if name == "G-halt":
        data.halt(date, start + ":00", after(end) + ":00" if end != "15:59" else None)
    return data


def allowed(rules, name):
    """Does an extended lifetime apply to this class? (IC-22, §2.5)"""
    if name == "G-halt":
        return rules["lifetime_rule"] == "SG-reopen"
    return name == "G-notrade" and (rules["lifetime_rule"] == "SG-nextbar"
                                    or rules["notrade_record"] == "nextbar_fill")


# Every way to hold a position whose entry bar is known: (file, level, entry bar).
ENTRIES = [("A1-paper.touch", None, "09:35"), ("A2-paper.through", None, "09:35"),
           ("A1-exec", "E0", "09:35"), ("A1-exec", "E1", "09:36"), ("A2-exec", "E2", "09:37"),
           ("B0-paper", None, "15:29"), ("B1-paper", None, "15:29"),
           ("B1-exec.text", "E0", "15:30"), ("B1-exec.code", "E1", "15:31")]


def entry_day(spec_id, entry_bar):
    """A long whose entry bar opens at 100 (A) or 102 (B) and closes 0.5 higher.
    The bars after it are still there."""
    if spec_id[0] == "A":
        data, date, base = long_day(Data([D0]), D0), D0, 100
    else:
        data, date, base = history().flat(T, "15:29", "15:58", "102"), T, 102
    return data.bar(date, entry_bar, base, base + 1, base, base + 0.5), date, base


def run_entry(data, spec_id, level, **changes):
    if level:
        changes["entry_level"] = level
    if spec_id[0] == "A":
        return run_a(data, spec_id, **changes)
    return go(data, spec_id, **changes)


class CarriedExitInTheEntryBar(unittest.TestCase):
    """IC-83, case 7a and the cases next to it."""

    def outcome(self, data, spec_id, level, **changes):
        out = run_entry(data, spec_id, level, **changes)
        session, (trade,) = out["sessions"][0], out["trades"]
        return session, trade

    def test_7a_by_class_and_by_lifetime_rule(self):
        for (spec_id, level, entry), between, rules in itertools.product(
                ENTRIES, ("G-notrade", "G-halt"), RULES):
            data, date, base = entry_day(spec_id, entry)
            gap(data, date, after(entry), "15:58", between)
            data.drop(date, "15:59", name="G-notrade")
            session, trade = self.outcome(data, spec_id, level, overrides=rules)
            paper_b = spec_id in ("B0-paper", "B1-paper")
            self.assertEqual(
                (session["status"], trade["entry_bar"], trade["exit_bar"], trade["entry_ref"],
                 trade["exit_ref"], trade["exit_type"], trade["exit_class"]),
                ("priced", entry, entry, base + 0.5 if paper_b else float(base), base + 0.5,
                 "scheduled", CONDITIONAL), (spec_id, level, between, rules))
            self.assertIn("scheduled_exit_carried", trade["flags"])
            self.assertNotIn("scheduled_exit_approx", trade["flags"])
            if spec_id[0] == "A":
                self.assertIn({"G-notrade": "carried_through_notrade",
                               "G-halt": "carried_through_halt"}[between], trade["flags"])

    def test_7a_costs_a_paper_file_of_strategy_b_its_costs(self):
        data, date, _ = entry_day("B1-paper", "15:29")
        gap(data, date, "15:30", "15:59", "G-notrade")
        session, trade = self.outcome(data, "B1-paper", None)
        # 0.001 a share on each order and 0.0035 commission on each: 1000 shares.
        self.assertAlmostEqual(trade["result_per_share"], -0.009, places=12)
        self.assertAlmostEqual(session["net"], -9.0, places=9)

    def test_7a_the_class_of_the_last_minute_decides(self):
        for (spec_id, level, entry), last in itertools.product(ENTRIES, CLASSES):
            data, date, _ = entry_day(spec_id, entry)
            gap(data, date, after(entry), "15:58", "G-notrade")
            gap(data, date, "15:59", "15:59", last)
            session, trade = self.outcome(data, spec_id, level)
            flag = {"G-notrade": "scheduled_exit_carried", "G-halt": "execution_unobservable",
                    }.get(last, "data_quality_unresolved")
            self.assertIn(flag, session["flags"])
            self.assertEqual(session["status"], "priced" if last == "G-notrade" else "unpriced")
            if last != "G-notrade":
                self.assertEqual(session["unpriced_context"], ["scheduled_exit"])
                self.assertEqual((trade["exit_bar"], trade["exit_ref"],
                                  trade["result_per_share"]), (None, None, None))

    def test_7a_one_unknown_minute_after_the_entry(self):
        for (spec_id, level, entry), name, where in itertools.product(
                ENTRIES, ("G-data", None), ("first", "middle", "15:58")):
            time = {"first": after(entry), "middle": "15:45"}.get(where, where)
            data, date, _ = entry_day(spec_id, entry)
            gap(data, date, after(entry), "15:59", "G-notrade")
            data.gaps = [g for g in data.gaps if g[1] != time]
            data.drop(date, time, name=name)
            session, trade = self.outcome(data, spec_id, level)
            self.assertEqual((session["status"], trade["exit_bar"], session["unpriced_context"]),
                             ("unpriced", None, ["open_position" if spec_id[0] == "A"
                                                 else "scheduled_exit"]))
            self.assertIn("data_quality_unresolved", session["flags"])

    def test_7a_one_later_bar_whatever_its_minute(self):
        for (spec_id, level, entry), where in itertools.product(
                ENTRIES, ("first", "15:45", "15:58")):
            time = after(entry) if where == "first" else where
            data, date, base = entry_day(spec_id, entry)
            gap(data, date, after(entry), "15:59", "G-notrade")
            data.gaps = [g for g in data.gaps if g[1] != time]
            data.bar(date, time, base, base + 1, base, base + 0.25)
            session, trade = self.outcome(data, spec_id, level)
            self.assertEqual((trade["exit_bar"], trade["exit_ref"], trade["exit_class"]),
                             (time, base + 0.25, CONDITIONAL))
            self.assertIn("scheduled_exit_carried", trade["flags"])

    def test_unknown_minute_after_the_last_decision_of_strategy_b(self):
        """IC-28: no effect while the last regular bar exists; unpriced when it
        is missing and the minute lies between the latest bar and the close."""
        for (spec_id, level, entry), name in itertools.product(ENTRIES[5:], ("G-data", None)):
            for where in (after(entry), "15:45", "15:58"):
                case = (spec_id, level, name, where)
                data, date, base = entry_day(spec_id, entry)
                whole_session, whole = self.outcome(data, spec_id, level)
                data.drop(date, where, name=name)
                session, trade = self.outcome(data, spec_id, level)
                self.assertEqual((session, trade), (whole_session, whole), case)
                self.assertEqual((session["status"], trade["exit_bar"]), ("priced", "15:59"))
                # Now the last regular bar is missing too, with a verified class.
                gap(data, date, after(where), "15:59", "G-notrade")
                session, trade = self.outcome(data, spec_id, level)
                self.assertEqual((session["status"], session["unpriced_context"],
                                  trade["exit_bar"]), ("unpriced", ["scheduled_exit"], None),
                                 case)
                self.assertIn("data_quality_unresolved", session["flags"])

    def test_unknown_minute_with_a_later_bar(self):
        """IC-28: with the last bar missing, an unknown minute before the latest
        existing bar changes nothing in Strategy B.  Strategy A has lost the
        position at that minute (§2.6)."""
        for (spec_id, level, entry), name in itertools.product(ENTRIES, ("G-data", None)):
            for first, last in ((after(entry), after(entry)), ("15:40", "15:44"),
                                ("15:49", "15:49"), (after(entry), "15:49")):
                data, date, base = entry_day(spec_id, entry)
                data.bar(date, "15:50", base, base + 1, base, base + 0.25)
                gap(data, date, "15:51", "15:59", "G-notrade")
                known = self.outcome(data, spec_id, level)
                data.drop(date, first, last, name)
                session, trade = self.outcome(data, spec_id, level)
                if spec_id[0] == "A":
                    self.assertEqual((session["status"], session["unpriced_context"]),
                                     ("unpriced", ["open_position"]))
                    continue
                self.assertEqual((session, trade), known)
                self.assertEqual((session["status"], trade["exit_bar"], trade["exit_ref"],
                                  trade["exit_class"], session["unpriced_context"]),
                                 ("priced", "15:50", base + 0.25, CONDITIONAL, []))
                self.assertIn("scheduled_exit_carried", trade["flags"])
                self.assertNotIn("data_quality_unresolved", session["flags"])

    def test_ic_91_a_halt_that_begins_inside_the_last_minute(self):
        """The class as listed decides, also when the halt record covers the
        whole minute (IC-64) and whether or not a later bar followed the entry."""
        for (spec_id, level, entry), (start, end), until in itertools.product(
                ENTRIES, (("15:59:20", None), ("15:59:59", "16:30:00"), ("15:59:00", None),
                          ("15:58:30", None)), ("entry", "15:58")):
            data, date, base = entry_day(spec_id, entry)
            if until == "entry":
                gap(data, date, after(entry), "15:58", "G-notrade")
            data.drop(date, "15:59", name="G-notrade")
            without = self.outcome(data, spec_id, level)
            data.halt(date, start, end)
            session, trade = self.outcome(data, spec_id, level)
            self.assertEqual((session, trade), without)
            self.assertEqual((session["status"], trade["exit_bar"], trade["exit_class"]),
                             ("priced", entry if until == "entry" else "15:58", CONDITIONAL))
            self.assertIn("scheduled_exit_carried", trade["flags"])
            self.assertNotIn("execution_unobservable", session["flags"])

    def test_ic_91_the_same_minute_listed_as_a_halt(self):
        """Covered in full it is a halt at the close; in part it is G-data (IC-19).
        Both leave the session unpriced."""
        for spec_id, level, entry in ENTRIES:
            for start, flag in (("15:59:00", "execution_unobservable"),
                                ("15:59:20", "data_quality_unresolved")):
                data, date, _ = entry_day(spec_id, entry)
                data.drop(date, "15:59", name="G-halt").halt(date, start, None)
                session, trade = self.outcome(data, spec_id, level)
                self.assertEqual((session["status"], session["unpriced_context"],
                                  trade["exit_bar"]), ("unpriced", ["scheduled_exit"], None))
                self.assertIn(flag, session["flags"])

    def test_stop_or_target_in_the_entry_bar_comes_first(self):
        for spec_id, level, entry in ENTRIES[:5]:
            for low, high, exit_type, ref in ((98.5, 101, "stop", 99.0),
                                              (100, 111, "target", 110.0),
                                              (98.5, 111, "stop", 99.0)):
                data, date, _ = entry_day(spec_id, entry)
                data.bar(date, entry, 100, high, low, 100.5)
                gap(data, date, after(entry), "15:59", "G-notrade")
                session, trade = self.outcome(data, spec_id, level)
                self.assertEqual((trade["exit_bar"], trade["exit_type"], trade["exit_ref"]),
                                 (entry, exit_type, ref))
                self.assertEqual("ambiguous_bar" in trade["flags"], (low, high) == (98.5, 111))

    def test_a_fill_beyond_the_stop_never_leaves_in_its_own_bar(self):
        for level, entry in (("E0", "09:35"), ("E1", "09:36"), ("E2", "09:37")):
            data, date, _ = entry_day("A1-exec", entry)
            data.bar(date, entry, "98.5", 101, "98", "100.5")
            session, trade = self.outcome(data, "A1-exec", level)
            self.assertEqual((trade["exit_type"], trade["exit_bar"]),
                             ("through_stop", after(entry)))
            for name in CLASSES:  # nothing after it: no price, not the fill bar's
                gapped, _, _ = entry_day("A1-exec", entry)
                gapped.bar(date, entry, "98.5", 101, "98", "100.5")
                gap(gapped, date, after(entry), "15:59", name)
                session, trade = self.outcome(gapped, "A1-exec", level)
                self.assertEqual((session["status"], trade["exit_bar"],
                                  session["unpriced_context"]),
                                 ("unpriced", None, ["fill_reference"]))


class ScheduledExitAfterAnExtendedFill(unittest.TestCase):
    """IC-83, case 7b and the cases next to it."""

    # (file, level, the fill-reference minute of the order)
    ORDERS = [("A1-exec", "E0", "09:35"), ("A1-exec", "E1", "09:36"), ("A2-exec", "E2", "09:37"),
              ("B1-exec.text", "E0", "15:30"), ("B1-exec.code", "E1", "15:31"),
              ("B0-paper", None, "15:29"), ("B1-paper", None, "15:29")]

    def day(self, spec_id, ref, name, until="15:58"):
        """The minutes from the fill reference on are missing; the next bar opens
        at 100 (A) or 102 (B) and closes 0.5 higher."""
        if spec_id[0] == "A":
            data, date, base = long_day(Data([D0]), D0), D0, 100
        else:
            data, date, base = history().flat(T, "15:28", "15:58", "102"), T, 102
        gap(data, date, ref, until, name)
        if name == "G-halt" and spec_id not in ("B0-paper", "B1-paper"):
            # Not known at the decision: its notice comes a minute before the gap
            # and after the decision time of E1; at E0 it is the gap's own start.
            data.halts[-1]["start"] = ref + ":00" if ref in ("09:35", "15:30") else (
                after(ref, -1) + ":30")
        if until != "15:59":
            data.bar(date, after(until), base, base + 1, base, base + 0.5)
        return data, date, base

    def known(self, spec_id, level, name):
        """At E0 the decision is at the fill reference's own start, so a halt
        that begins there is known (IC-17); a paper file of B: IC-20."""
        return name == "G-halt" and level in ("E0", None)

    def test_7b_by_class_and_by_lifetime_rule(self):
        seen = set()
        for (spec_id, level, ref), name, rules in itertools.product(
                self.ORDERS, CLASSES, RULES):
            data, date, base = self.day(spec_id, ref, name)
            out = run_entry(data, spec_id, level, overrides=rules)
            session, label = out["sessions"][0], (spec_id, level, name, rules)
            if self.known(spec_id, level, name):
                self.assertEqual((session["status"], out["trades"]), ("priced", []), label)
                self.assertIn("no_order_halt", session["flags"])
                continue
            if allowed(rules, name):
                trade, = out["trades"]
                paper = level is None
                self.assertEqual(
                    (trade["entry_bar"], trade["exit_bar"], trade["entry_ref"],
                     trade["exit_ref"], trade["exit_type"], trade["entry_class"],
                     trade["exit_class"], trade["flags"], session["status"]),
                    ("15:59", "15:59", float(base), base + 0.5, "scheduled", PROXY,
                     IDEAL_B if paper else "scheduled_close",
                     [] if paper else ["scheduled_exit_approx"], "priced"), label)
                seen.add((spec_id[0], paper, name))
                continue
            self.assertEqual(out["trades"], [], label)
            if name == "G-notrade":
                expected = ("unpriced" if rules["notrade_record"] == "unpriced" else "priced",
                            "entry_expired_no_print")
            elif name == "G-halt":
                expected = ("unpriced", "execution_unobservable")
            else:
                expected = ("unpriced", "data_quality_unresolved")
            self.assertEqual(session["status"], expected[0], label)
            self.assertIn(expected[1], session["flags"], label)
        self.assertEqual(seen, {("A", False, "G-notrade"), ("A", False, "G-halt"),
                                ("B", False, "G-notrade"), ("B", False, "G-halt"),
                                ("B", True, "G-notrade")})

    def test_7b_next_to_it(self):
        rules = {"lifetime_rule": "SG-nextbar"}
        for spec_id, level, ref in self.ORDERS:
            # The next bar is not the last one: two different bars.
            data, date, base = self.day(spec_id, ref, "G-notrade", until="15:57")
            data.bar(date, "15:59", base, base + 1, base, base + 0.75)
            trade, = run_entry(data, spec_id, level, overrides=rules)["trades"]
            self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["exit_ref"]),
                             ("15:58", "15:59", base + 0.75))
            # The same with the last bar gone: the extended fill's own bar, case 7a.
            data.drop(date, "15:59", name="G-notrade")
            trade, = run_entry(data, spec_id, level, overrides=rules)["trades"]
            self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["entry_ref"],
                              trade["exit_ref"], trade["exit_class"]),
                             ("15:58", "15:58", float(base), base + 0.5, CONDITIONAL))
            # No bar left at all: the order finds nothing.
            data, date, base = self.day(spec_id, ref, "G-notrade", until="15:59")
            out = run_entry(data, spec_id, level, overrides=rules)
            self.assertEqual((out["trades"], out["sessions"][0]["status"]), ([], "priced"))
            # One unknown minute in the search: IC-21.
            for name in ("G-data", None):
                data, date, base = self.day(spec_id, ref, "G-notrade")
                data.gaps = [g for g in data.gaps if g[1] != "15:45"]
                data.drop(date, "15:45", name=name)
                out = run_entry(data, spec_id, level, overrides=rules)
                self.assertEqual((out["trades"], out["sessions"][0]["status"]),
                                 ([], "unpriced"))

    def test_7b_levels_of_strategy_a_come_first(self):
        rules = {"lifetime_rule": "SG-nextbar"}
        for bar, expected in (((100, 100.2, 98.8, 100), ("stop", 99.0, "15:59")),
                              ((100, 111, 99.5, 100), ("target", 110.0, "15:59")),
                              ((98.5, 101, 98, 100), (None, None, None))):
            data, date, _ = self.day("A1-exec", "09:36", "G-notrade")
            out = run_a(data.bar(date, "15:59", *bar), overrides=rules)
            trade, = out["trades"]
            self.assertEqual((trade["exit_type"], trade["exit_ref"], trade["exit_bar"]), expected)
        # The last one was filled beyond the stop: no bar follows, no price.
        self.assertEqual(out["sessions"][0]["flags"],
                         ["data_quality_unresolved", "filled_through_stop"])


class GapClassAtTheClose(unittest.TestCase):
    """INTERFACE §3.4: a fill-reference minute at or after the close has the
    class `none`, whatever the data set holds for it."""

    def closing_row(self, close, prepare):
        last = after(close, -1)
        data = long_day(Data([D0], closes={D0: close}), D0)
        for m in [m for m in data.bars[D0] if m >= mins(close)]:
            del data.bars[D0][m]
        data.drop(D0, "09:36", after(close, -2), "G-notrade")
        data.bar(D0, last, "98.5", 101, 98, 100)  # filled beyond the stop
        prepare(data)
        out = run_a(data, overrides={"lifetime_rule": "SG-nextbar"})
        opening, closing = out["orders"]
        self.assertEqual((opening["fill_ts"], closing["fill_ref_bar_start_ts"]),
                         (last + ":00", close + ":00"))
        self.assertEqual((closing["outcome"], closing["fill_ts"], out["sessions"][0]["status"]),
                         ("data_quality_unresolved", None, "unpriced"))
        return closing["gap_class"]

    def test_gap_class(self):
        for close in ("16:00", "13:00"):
            def listed(name):
                return lambda data: data.gaps.append([D0, close, name])

            def halted(data):
                listed("G-halt")(data)
                data.halt(D0, close + ":00", None)

            def bar_there(data):  # a row after the close is no bar of the session
                data.bar(D0, close, 100, 100, 100, 100)
            for prepare in (lambda data: None, listed("G-notrade"), listed("G-data"), halted,
                            bar_there):
                self.assertEqual(self.closing_row(close, prepare), "none")

    def test_the_minute_before_keeps_its_class(self):
        for name in CLASSES:
            data = long_day(Data([D0]), D0).drop(D0, "09:36", "15:57", "G-notrade")
            data.bar(D0, "15:58", "98.5", 101, 98, 100)
            gap(data, D0, "15:59", "15:59", name)
            out = run_a(data, overrides={"lifetime_rule": "SG-nextbar"})
            self.assertEqual(out["orders"][1]["gap_class"], name or "none")


class WarmUpSessions(unittest.TestCase):
    """IC-76, last item: a warm-up session carries no flag, whatever it read."""
    FLAG = "recovered_second_source"

    def recovered(self, data, date, time):
        row = data.bars[date][mins(time)]
        return data.drop(date, time).recover(date, time, *row[:4])

    def test_a_recovered_bar_read_by_a_warm_up_session(self):
        for spec_id, time in itertools.product(
                ("B0-paper", "B1-paper", "B2-paper", "B1-exec.text", "B2-exec.code"),
                ("09:30", "10:29", "10:15", "15:59")):
            out = go(self.recovered(history(), DATES[4], time), spec_id, first=DATES[0],
                     last=DATES[13])
            self.assertEqual({(s["status"], tuple(s["flags"])) for s in out["sessions"]},
                             {("warmup", ())})
            self.assertEqual((out["cell"]["class"], out["cell"]["recovered"],
                              out["cell"]["flag_sessions"]), (None, [], {}))

    def test_the_cell_does_not_count_it(self):
        # The recovered close of DATES[4] is the previous close of a warm-up
        # session and of no other; that of DATES[13] is the one of T.
        for source, name, flagged in ((DATES[4], "complete", []),
                                      (DATES[13], "complete_recovered", [T])):
            out = go(self.recovered(history(), source, "15:59"), "B1-paper", first=DATES[0])
            self.assertEqual((out["cell"]["class"], out["cell"]["recovered"]), (name, flagged))
            self.assertEqual([s["date"] for s in out["sessions"] if s["flags"]], flagged)


class SignalExitInTheEntryBar(unittest.TestCase):
    """IC-83, case 7c and the cases next to it.  The decision at 10:00 opens a
    long at a carried price of 102."""

    def day(self, name="G-notrade", until="10:28", close="100.5", date=T):
        data = history().flat(date, "09:58", "09:58", "102")
        gap(data, date, "09:59", until, name)
        return data.bar(date, after(until), 102, 102, close, close)

    def test_7c_by_class_and_by_lifetime_rule(self):
        for spec_id, name, rules in itertools.product(
                ("B1-paper", "B2-paper"), CLASSES, RULES):
            date = T if spec_id == "B1-paper" else T2
            out = go(self.day(name, date=date), spec_id, first=date, last=date, overrides=rules)
            session, label = out["sessions"][0], (spec_id, name, rules)
            if allowed(rules, name) and name == "G-notrade":
                trade, = out["trades"]
                self.assertEqual(
                    (trade["entry_bar"], trade["exit_bar"], trade["entry_ref"],
                     trade["exit_ref"], trade["exit_type"], trade["entry_class"],
                     trade["exit_class"], trade["flags"]),
                    ("10:29", "10:29", 102.0, 100.5, "signal", PROXY, IDEAL_B, []), label)
                self.assertEqual([d["action"] for d in out["decisions"]][:2],
                                 ["open_long", "close"])
                continue
            self.assertEqual(out["trades"], [], label)
            flag, status = {
                "G-notrade": ("entry_expired_no_print",
                              "unpriced" if rules["notrade_record"] == "unpriced" else "priced"),
                "G-halt": ("no_order_halt", "priced")}.get(
                    name, ("data_quality_unresolved", "unpriced"))
            self.assertIn(flag, session["flags"], label)
            self.assertEqual(session["status"], status, label)

    def test_7c_a_reversal(self):
        out = go(self.day(close="98"), "B0-paper", overrides={"lifetime_rule": "SG-nextbar"})
        shown = [(t["side"], t["entry_bar"], t["entry_ref"], t["exit_bar"], t["exit_ref"])
                 for t in out["trades"]]
        self.assertEqual(shown[0], (1, "10:29", 102.0, "10:29", 98.0))
        self.assertEqual(shown[1][:3], (-1, "10:29", 98.0))
        self.assertEqual(out["trades"][1]["entry_class"], IDEAL_B)

    def test_7c_next_to_it(self):
        rules = {"lifetime_rule": "SG-nextbar"}
        # The bar one minute earlier: entered in 10:28, closed at the close of 10:29.
        data = self.day(until="10:27", close="102").bar(T, "10:29", 102, 102, "100.5", "100.5")
        trade, = go(data, "B1-paper", overrides=rules)["trades"]
        self.assertEqual((trade["entry_bar"], trade["exit_bar"]), ("10:28", "10:29"))
        # One minute later: still working at 10:30 (IC-26), closed at 11:00.
        data = self.day(until="10:29").flat(T, "10:59", "10:59", "100.5")
        out = go(data, "B1-paper", overrides=rules)
        self.assertEqual([d["action"] for d in out["decisions"]][:3],
                         ["open_long", "working", "close"])
        self.assertEqual((out["trades"][0]["entry_bar"], out["trades"][0]["exit_bar"]),
                         ("10:30", "10:59"))
        # The price holds: nothing is closed in the entry's bar.
        out = go(self.day(close="102"), "B1-paper", overrides=rules)
        self.assertEqual(out["decisions"][1]["action"], "none")

    def test_7c_an_exec_file_cannot(self):
        rules = {"lifetime_rule": "SG-nextbar"}
        for level, exit_bar in (("E0", "10:30"), ("E1", "10:31")):
            data = history().flat(T, "09:58", "10:00", "102")
            gap(data, T, "10:00" if level == "E0" else "10:01", "10:28", "G-notrade")
            data.bar(T, "10:29", 102, 102, "100.5", "100.5")
            trade = go(data, "B1-exec.text", entry_level=level, overrides=rules)["trades"][0]
            self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["exit_type"]),
                             ("10:29", exit_bar, "signal"))


class NotebookOfSixRows(unittest.TestCase):
    """IC-83, scope: the code of a notebook enters and leaves in one row."""

    def test_the_last_row_is_the_entrys_own(self):
        data = long_day(long_day(Data(D[:2]), D0), D1).bar(D1, "09:35", 100, 101, 100, "100.5")
        data.drop(D1, "09:36", "15:59")
        for spec_id in ("A-nb2025", "A-nb2026"):
            trade, = run_a(data, spec_id, D[:2])["trades"]
            self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["exit_ref"],
                              trade["exit_type"], trade["exit_class"], trade["flags"]),
                             ("09:35", "09:35", 100.5, "scheduled", IDEAL_A, []))


class Shape(unittest.TestCase):
    """The fields of INTERFACE §3, each table in full."""
    TRADE = {"date", "side", "shares", "entry_bar", "entry_ref", "entry_price", "entry_class",
             "stop", "target", "exit_bar", "exit_ref", "exit_price", "exit_class", "exit_type",
             "stop_exit_ref", "result_per_share", "net", "R_real", "R_budget", "R_stop",
             "adv_exit_ref", "adv_exit_price", "adv_net", "account_risk", "entry_participation",
             "exit_participation", "flags"}
    CELL = {"class", "n_sessions", "n_priced", "n_unpriced", "n_warmup", "unpriced_own",
            "unpriced_equity_only", "equity_unknown_from", "recovered", "headline",
            "descriptive", "or_low", "or_high", "band_vwap", "flag_sessions"}
    SEVEN = {"total_return", "ann_return", "mean_ret", "mean_ret_252", "ann_vol", "sharpe",
             "max_drawdown"}

    def test_fields(self):
        a = long_day(long_day(Data(D), D0), D1)
        b = history().flat(T2, "10:29", "11:28", "102")
        outs = [run(a.build(), spec(s, D)) for s in SPEC_IDS if s[0] == "A"]
        outs += [go(b, s, first=DATES[0], last=DATES[-1]) for s in SPEC_IDS if s[0] == "B"]
        for out in outs:
            self.assertEqual(set(out), {"label", "status", "spec_id", "settings", "run",
                                        "test_inputs", "sessions", "trades", "decisions",
                                        "orders", "cell"})
            self.assertTrue(out["trades"], out["spec_id"])
            for trade in out["trades"]:
                self.assertEqual(set(trade), self.TRADE)
            if "-nb" in out["spec_id"]:
                self.assertIsNone(out["cell"])
            elif "-code-" in out["spec_id"]:
                self.assertEqual(set(out["cell"]), {"withheld", "class"})
            else:
                self.assertEqual(set(out["cell"]), self.CELL)
                self.assertEqual(set(out["cell"]["headline"]), self.SEVEN)
        data = long_day(Data(D), D0).drop(D0, "10:00", name="G-data")
        cell = run_a(data, dates=D)["cell"]
        self.assertEqual(set(cell["descriptive"]), self.SEVEN | {"n", "of"})


if __name__ == "__main__":
    unittest.main()
