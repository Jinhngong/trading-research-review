"""What may enter a program: bars of the second source (IC-92), decimal strings,
dividend records and objects (IC-87), the frozen values of a file (IC-94); and
the three open points of section 15 that concern a halt or SX-adv (IC-17, IC-91,
IC-93).  Expected figures are worked by hand from the text."""

import contextlib
import copy
import itertools
import json
import os
import re
import tempfile
import unittest
from fractions import Fraction

from independent import InputError, SpecError, frozen, run
from independent.config import SPEC_IDS, load_spec, specs_dir
from independent.decimals import double, exact, is_decimal
from independent.tests import test_code_files as code
from independent.tests.synth import Data, mins, run_tested, spec, weekdays
from independent.tests.test_a import D, D0, D1, long_day, short_day
from independent.tests.test_b import DATES, T, go, history
from independent.tests.test_conventions import run_a
from independent.tests.test_run import random_market

EXEC = [s for s in SPEC_IDS if "-exec" in s]
FD = weekdays(2)
FLAT = Data(FD).build()

DECIMAL = ("0", "7", "-1", "-0.5", "100", "100.00", "007.50", "0.0001")
NOT_DECIMAL = ("1/3", "1e3", "1E3", ".5", "5.", "+1", " 1", "1 ", "1\n", "", "-", "--1", "-.5",
               "1_000", "1,000", "1.2.3", "0x10", "NaN", "inf", "Infinity", "-inf",
               "\u0661", "\uff11")  # the last two are digits of other scripts


class DecimalStrings(unittest.TestCase):
    """IC-87, first item."""

    def test_the_definition(self):
        for text in DECIMAL:
            self.assertTrue(is_decimal(text), text)
            self.assertEqual((exact(text), double(text)), (Fraction(text), float(text)))
        for text in NOT_DECIMAL + (None, 1, 1.5, True, ["1"], {}):
            self.assertFalse(is_decimal(text), text)
            self.assertIsNone(exact(text))
            self.assertNotEqual(double(text), double(text))

    def test_as_a_price_it_is_not_a_number(self):
        """In every family the output is the one of a price written "NaN"."""
        for spec_id, data, dates, date, time in (
                ("A1-paper.touch", long_day(Data([D0]), D0), [D0], D0, "09:33"),
                ("A1-exec", long_day(Data([D0]), D0), [D0], D0, "10:00"),
                ("A-nb2025", long_day(long_day(Data(D[:2]), D0), D1), D[:2], D1, "09:35"),
                ("A-nb2026", long_day(long_day(Data(D[:2]), D0), D1), D[:2], D1, "15:59"),
                ("B1-paper", history(), DATES, T, "10:29"),
                ("B2-exec.code", history(), DATES, DATES[15], "09:30"),
                ("B1-code-py", code.market(), code.DATES, code.DATES[15], "10:29"),
                ("B2-code-matlab", code.market(), code.DATES, code.DATES[16], "15:59")):
            plain = data.build()
            row = next(r for r in plain["primary"] if r[:2] == [date, time])
            normal, changed = run(plain, spec(spec_id, dates)), []
            for place in range(2, 6):
                kept, row[place] = row[place], "NaN"
                missing = run(plain, spec(spec_id, dates))
                changed.append(missing != normal)
                for text in ("1e2", " 100", "+100", "100.", "inf", "300/3"):
                    row[place] = text
                    self.assertEqual(run(plain, spec(spec_id, dates)), missing,
                                     (spec_id, place, text))
                row[place] = kept
            self.assertTrue(any(changed), spec_id)  # the bar is read at all

    def test_a_decimal_price_may_be_negative_or_padded(self):
        data = long_day(Data([D0]), D0)
        plain = run_a(data)
        data.bars[D0][mins("10:00")][:4] = ["0100", "0100.0", "100.000", "00100.00"]
        self.assertEqual(run_a(data), plain)
        data.bars[D0][mins("10:00")][2] = "-1"  # a decimal, and no valid price (IC-07)
        self.assertEqual(run_a(data)["sessions"][0]["unpriced_context"], ["open_position"])

    def test_in_a_run_it_is_refused_with_the_reason_of_its_field(self):
        grid = {"scenario": "Grid", "s_in": "0.01", "s_out": "0.01", "s_stop": "0.03",
                "c": "0.0035"}
        delays = {"feed": "1", "wait": "1", "proc": "1", "tx": "1"}
        same = {"1": ("1e0", "+1", "1.", "2/2", " 1", "1 "), "0.01": ("1e-2", ".01", "1/100"),
                "0.0035": ("35e-4", ".0035"), "0.03": ("3e-2", "+0.03")}
        for spec_id in ("A1-exec", "B2-exec.text"):
            self.assertEqual(run(FLAT, spec(spec_id, FD, cost=grid, delays=delays))["status"],
                             "completed")
            for name, value in delays.items():
                for text in same[value]:
                    out = run(FLAT, spec(spec_id, FD, delays=dict(delays, **{name: text})))
                    self.assertEqual(out["refusal"], "delay_condition", (name, text))
            for name in ("s_in", "s_out", "s_stop", "c"):
                for text in same[grid[name]]:
                    changed = dict(grid, **{name: text})
                    if name in ("s_in", "s_out"):  # keep the two equal
                        changed.update(s_in=text, s_out=text)
                    out = run(FLAT, spec(spec_id, FD, cost=changed))
                    self.assertEqual(out["refusal"], "cost_not_defined", (name, text))
        for text in same["1"]:
            self.assertEqual(run(FLAT, spec("A1-exec", FD, lambda_stop=text))["refusal"],
                             "delay_condition")

    def test_in_a_test_input_it_is_refused(self):
        cap, cost = {"long": "4", "short": "3"}, dict.fromkeys(("s_in", "s_out", "s_stop", "c"),
                                                               "1")
        for text in ("1e0", "+1", "1.", "2/2", " 1", "1 ", ".5"):
            for spec_id, tested in (
                    [("A-nb2025", {"target_R": text}), ("B1-code-py", {"A_0": text})]
                    + [("A1-exec", {"cap": dict(cap, **{k: text})}) for k in cap]
                    + [("B1-exec.text", {"cost": dict(cost, **{k: text})}) for k in cost]):
                out = run_tested(FLAT, spec(spec_id, FD), tested)
                self.assertEqual(out["refusal"], "test_input_not_defined", tested)

    def test_a_price_that_is_no_string(self):  # this program's choice (IC-87)
        for value in (100, 100.0, None):
            for source in ("primary", "second"):
                data = Data(FD).recover(FD[0], "09:30", 100, 100, 100, 100).build()
                rows = data["primary"] if source == "primary" else data["second"]["rows"]
                rows[0][4] = value
                with self.assertRaises(InputError):
                    run(data, spec("A1-exec", FD))


class DividendRecords(unittest.TestCase):
    """IC-87, the item on two dividend records; INTERFACE §1."""

    def data(self, *records):
        built = copy.deepcopy(FLAT)
        built["dividends"] = [{"ex_date": date, "amount": amount} for date, amount in records]
        return built

    def test_two_records_for_one_date_stop_the_loader(self):
        a, b = FD
        for records in (((b, "0.5"), (b, "0.5")), ((b, "0.5"), (a, "1"), (b, "0.25")),
                        ((b, None), (b, "0.5")), ((b, None), (b, None)),
                        (("2099-01-01", "1"), ("2099-01-01", "2"))):  # not a session either
            for spec_id in SPEC_IDS:
                with self.assertRaises(InputError):
                    run(self.data(*records), spec(spec_id, FD))
        # A run that is refused is refused first.
        self.assertEqual(run(self.data((b, "1"), (b, "1")), spec("A1-exec", FD, cost=None))
                         ["refusal"], "cost_not_defined")

    def test_one_record_for_each_date(self):
        for spec_id in SPEC_IDS:
            self.assertEqual(run(self.data((FD[0], "0.5"), (FD[1], None)), spec(spec_id, FD))
                             ["status"], "completed")

    def test_an_amount_that_is_no_decimal_string(self):  # this program's choice (IC-87)
        for amount in ("1e-1", ".5", "half", "NaN", 0.5, 1):
            for spec_id in ("A1-paper.touch", "B1-exec.code", "B1-code-py"):
                with self.assertRaises(InputError):
                    run(self.data((FD[1], amount)), spec(spec_id, FD))


class AnObjectIsExpected(unittest.TestCase):
    """IC-87, the items on a field that should hold an object and on a field that
    a run does not use."""
    WRONG = ("", "x", "A_0", "scenario", 0, 1, 1.5, True, False, [], ["feed"], [["a", "b"]])

    def refused(self, spec_id, tested=None, **changes):
        return run(FLAT, spec(spec_id, FD, **changes), tested).get("refusal")

    def test_overrides(self):
        for spec_id in SPEC_IDS:
            for value in self.WRONG:
                self.assertEqual(self.refused(spec_id, overrides=value), "setting_not_defined",
                                 (spec_id, value))
            self.assertIsNone(self.refused(spec_id, overrides=None))
            self.assertIsNone(self.refused(spec_id, overrides={}))
        # A list that names a test input's field is no key inside `overrides`.
        for value in ("A_0", ["A_0"]):
            self.assertEqual(self.refused("B0-paper", {"A_0": "1"}, overrides=value),
                             "setting_not_defined")

    def test_delays(self):
        """Refused where they are used; not looked at anywhere else, whatever
        they hold (IC-87, last item)."""
        for spec_id in SPEC_IDS:
            for level in (("E0", "E1", "E2") if spec_id in EXEC else (None,)):
                if level == "E2" and spec_id.startswith("B"):
                    continue
                expected = None if level in (None, "E0") else "delay_condition"
                for value in self.WRONG + (None, {}, {"feed": "1e3"}, {"other": []}):
                    self.assertEqual(self.refused(spec_id, delays=value, entry_level=level),
                                     expected, (spec_id, level, value))

    def test_fields_that_are_not_used_change_nothing(self):
        for spec_id in SPEC_IDS:
            level = "E0" if spec_id in EXEC else None
            plain = run(FLAT, spec(spec_id, FD, entry_level=level))
            changes = [{"delays": value} for value in self.WRONG]
            if not (spec_id in EXEC and spec_id.startswith("A")):
                changes += [{"lambda_stop": value} for value in self.WRONG + ({}, "-1")]
            for change in changes:
                out = run(FLAT, spec(spec_id, FD, entry_level=level, **change))
                self.assertEqual(dict(out, run=None), dict(plain, run=None), (spec_id, change))
        for value in self.WRONG + (None, {}, "0", "-1"):  # one that is used
            self.assertEqual(self.refused("A1-exec", entry_level="E0", lambda_stop=value),
                             "delay_condition")

    def test_margin_and_cost(self):
        for spec_id in SPEC_IDS:
            for value in self.WRONG:
                self.assertEqual(self.refused(spec_id, margin=value), "margin_not_defined")
                self.assertEqual(self.refused(spec_id, cost=value), "cost_not_defined")

    def test_test_inputs(self):
        for spec_id in SPEC_IDS:
            for value in self.WRONG:
                out = run(FLAT, spec(spec_id, FD), value)
                self.assertEqual((out["refusal"], out["test_inputs"]),
                                 ("test_input_not_defined", value))


class SecondSourceBar(unittest.TestCase):
    """IC-92."""
    # o, h, l, c around 100: each fails one part of the test.
    FAIL = [("NaN", "101", "99", "100"), ("100", "NaN", "99", "100"), ("100", "101", "0", "100"),
            ("100", "101", "-1", "100"), ("100", "101", "99", "1e2"),
            ("101.01", "101", "99", "100"), ("98.99", "101", "99", "100"),
            ("100", "101", "99", "101.01"), ("100", "101", "99", "98.99"),
            ("100", "99", "101", "100")]
    # The edges of the range belong to it.
    PASS = [("99", "101", "99", "101"), ("101", "101", "99", "99"), ("100", "100", "100", "100")]

    CASES = [("A1-paper.touch", "A"), ("A1-exec", "A"), ("A-nb2025", "A"), ("A-nb2026", "A"),
             ("B0-paper", "B"), ("B1-paper", "B"), ("B1-exec.code", "B"), ("B2-exec.text", "B"),
             ("B1-code-py", "B"), ("B2-code-matlab", "B")]

    def market(self, strategy):
        if strategy == "A":
            return long_day(long_day(Data(D[:2]), D0), D1), D[:2], D1
        return history(), DATES, DATES[16]

    def test_the_same_test_for_every_file_and_minute(self):
        """A bar that fails recovers nothing.  A G-notrade minute becomes G-data
        by it, and every other minute stays as it was."""
        for spec_id, strategy in self.CASES:
            for time in ("09:30", "09:33", "10:29", "13:07", "15:59"):
                for state in ("G-data", None, "G-notrade", "invalid"):
                    data, dates, date = self.market(strategy)
                    if state == "invalid":
                        data.bars[date][mins(time)][3] = "NaN"
                    else:
                        data.drop(date, time, name=state)
                    if state == "G-notrade":
                        data.gaps[-1][2] = "G-data"
                    without = run(data.build(), spec(spec_id, dates))
                    if state == "G-notrade":
                        data.gaps[-1][2] = state
                    for bars, equal in ((self.FAIL, True), (self.PASS, False)):
                        for bar in bars:
                            data.second = None
                            data.recover(date, time, *bar)
                            out = run(data.build(), spec(spec_id, dates))
                            if equal:
                                self.assertEqual(out, without, (spec_id, time, state, bar))
                            elif strategy == "A" and time in ("09:30", "09:33"):
                                self.assertNotEqual(out, without, (spec_id, time, state, bar))

    def test_any_bar_contradicts_no_trade(self):
        """In any minute and for every file.  A halt record still governs, and a
        source that cannot be used contradicts nothing (IC-63, IC-64)."""
        for spec_id in SPEC_IDS:
            clean, dates, date = self.market(spec_id[0])
            whole = run(clean.build(), spec(spec_id, dates))
            # B0 reads no VWAP: 12:59 is a decision bar, 13:07 only a VWAP bar.
            for time in (("09:30", "09:35", "10:30", "15:59") if spec_id[0] == "A" else
                         ("09:30", "10:29", "12:59" if spec_id[:2] == "B0" else "13:07",
                          "15:59")):
                good = clean.bars[date][mins(time)][:4]
                bad = [good[0], good[1], good[2], str(float(good[1]) + 1)]

                def out(name, halted, bar, usable=True):
                    data = copy.deepcopy(clean).drop(date, time, name=name)
                    if halted:
                        data.halt(date, time + ":00",
                                  "%02d:%02d:00" % divmod(mins(time) + 1, 60))
                    if bar:
                        data.recover(date, time, *bar)
                        data.second["convention_proof"] = usable
                    return run(data.build(), spec(spec_id, dates))

                case = (spec_id, time)
                governed, nothing = out("G-notrade", True, None), out("G-notrade", False, None)
                for bar in (good, bad):
                    self.assertEqual(out("G-notrade", True, bar), governed, case)
                    self.assertEqual(out("G-notrade", False, bar, usable=False), nothing, case)
                unknown = out("G-data", False, None)
                self.assertEqual(out("G-notrade", False, bad), unknown, case)
                if spec_id not in ("A-nb2025", "A-nb2026") and time != "09:35":
                    self.assertNotEqual(unknown, nothing, case)
                recovered = out("G-data", False, good)
                self.assertEqual(out("G-notrade", False, good), recovered, case)
                # The figures are those of the whole data set.
                self.assertEqual([[t[k] for k in t if k != "flags"] for t in recovered["trades"]],
                                 [[t[k] for k in t if k != "flags"] for t in whole["trades"]],
                                 (spec_id, time))

    def test_a_bar_that_passes_is_used(self):
        data = long_day(Data([D0]), D0).drop(D0, "10:00", name="G-notrade")
        for bar, status, flags in (
                (None, "priced", ["carried_through_notrade", "scheduled_exit_approx"]),
                (("100", "101", "99.5", "101"), "priced",
                 ["recovered_second_source", "scheduled_exit_approx"]),
                (("100", "101", "99.5", "101.5"), "unpriced", ["data_quality_unresolved"])):
            data.second = None
            if bar:
                data.recover(D0, "10:00", *bar)
            session = run_a(data)["sessions"][0]
            self.assertEqual((session["status"], session["flags"]), (status, flags))
        # Strategy A keeps a delivered bar of the same shape (IC-07): the test is
        # stricter for the second source.
        data = long_day(Data([D0]), D0).bar(D0, "10:00", "100", "101", "99.5", "101.5")
        self.assertEqual(run_a(data)["sessions"][0]["flags"], ["scheduled_exit_approx"])


# -- IC-94 -------------------------------------------------------------------

@contextlib.contextmanager
def file_with(spec_id, change, block_name="fixed"):
    """The specification file with `change` applied to one of its blocks, or to
    the whole configuration."""
    with open(os.path.join(specs_dir(), spec_id + ".md"), encoding="utf-8") as handle:
        text = handle.read()
    block = re.search(r"```json\n(.*?)\n```", text, re.S)
    config = json.loads(block.group(1))
    change(config[block_name] if block_name else config)
    before = os.environ.get("SPECS_DIR")
    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(folder, spec_id + ".md"), "w", encoding="utf-8") as handle:
            handle.write(text[:block.start(1)] + json.dumps(config) + text[block.end(1):])
        os.environ["SPECS_DIR"] = folder
        try:
            yield
        finally:
            if before is None:
                del os.environ["SPECS_DIR"]
            else:
                os.environ["SPECS_DIR"] = before


def strategy_a_markets():
    """Risk and cap bind in turn; a high exactly on the target, one tick beyond
    it, and an early close with rows after it."""
    dates = weekdays(6)
    data = Data(dates, closes={dates[4]: "13:00"})
    for i, date in enumerate(dates):
        long_day(data, date)
        if i == 2:  # a stop 0.05 away: the leverage cap binds
            data.flat(date, "09:30", "09:33", "99.95")
            data.bar(date, "09:34", "99.95", "100", "99.95", "100")
        data.flat(date, "15:59", "15:59", "101")
    data.bar(dates[1], "10:00", 105, "110.00", 105, 108)
    data.bar(dates[2], "10:00", 100, 100, "99.5", "99.5")
    data.bar(dates[3], "10:00", 105, "110.01", 105, 108)
    in_doubles = 100.0 * (1 + 10.0 * abs(99.0 / 100.0 - 1))  # as a notebook has it
    data.bar(dates[5], "10:00", 105, repr(in_doubles), 105, 108)
    data.bar(dates[4], "14:00", 105, 113, 105, 108)
    for m in range(mins("13:01"), mins("16:00")):
        data.bars[dates[4]].setdefault(m, ["102"] * 4 + [1000])
    return [(data, dates)]


def strategy_b_markets():
    """Quiet random bars, where the leverage cap binds, and closes that jump by
    several percent, where the volatility target does.  Both with dividends."""
    dates, quiet = random_market(20, seed=5)
    jumps = history(weekdays(20))
    for i, date in enumerate(jumps.dates):
        jumps.bars[date][mins("15:59")] = ["101", "106", "95", "105.5" if i % 2 else "95.5", 1000]
        jumps.flat(date, "10:59", "15:58", "103" if i % 3 else "98")
    for data in (quiet, jumps):
        for date in data.dates[14:]:
            data.dividends.append({"ex_date": date, "amount": "0.75"})
    return [(quiet, dates), (jumps, jumps.dates)]


MARKETS = {"A": strategy_a_markets(), "B": strategy_b_markets()}


def results(spec_id):
    """Everything a file produces on its markets, one output after another."""
    for data, dates in MARKETS[spec_id[0]]:
        for tested in (None, {"A_0": "20000"}, {"target_R": "10"}):
            if tested and "target_R" in tested and spec_id != "A-nb2025":
                continue
            out = run(data.build(), spec(spec_id, dates), tested)
            yield {key: out[key] for key in ("sessions", "trades", "decisions", "orders",
                                             "cell")}


class FrozenValues(unittest.TestCase):
    """IC-94."""

    # Where a changed value is taken and used.  Everywhere else it stops the
    # program.
    A_TAKEN = {"A_0", "risk_fraction"}
    TAKEN = {"A-paper": A_TAKEN | {"cap", "target_R", "target_test", "commission_per_share"},
             "A-nb": A_TAKEN | {"cap", "target_test", "bars_after_early_close",
                                "commission_per_share"},
             "A-exec": A_TAKEN | {"target_R", "tick"},
             "B-paper": {"A_0", "window", "position_rule", "previous_close",
                         "commission_per_share", "slippage_per_share"},
             "B-exec": {"A_0", "window"},
             "B-code": {"A_0", "commission_per_share", "min_commission_per_order"}}

    def taken(self, spec_id):
        block = load_spec(spec_id)
        keys = set(self.TAKEN[block["strategy"] + "-" + block["family"]])
        if spec_id.startswith("B2") and block["family"] == "code":
            keys |= {"target_vol", "max_leverage"}  # elsewhere with `sizing`, below
        return keys

    @staticmethod
    def variants(key, value, everywhere):
        """Other values of a key: near ones, and those of the other files."""
        if isinstance(value, int):
            return [value - 1, value + 1]
        if value is None:
            return ["x"] + [v for v in everywhere if v is not None]
        if isinstance(value, list):
            return [value[:-1], value + ["EQ"], []]
        other = [v for v in everywhere if v != value]
        if is_decimal(value):
            return other + [str(float(value) * 1.5) if float(value) else "0.01"]
        return other + [value + " ", value.upper() + "?", None]

    def test_every_key_of_every_file_is_taken_or_compared(self):
        blocks = {spec_id: load_spec(spec_id)["fixed"] for spec_id in SPEC_IDS}
        everywhere = {}
        for fixed in blocks.values():
            for key, value in fixed.items():
                if value not in everywhere.setdefault(key, []):
                    everywhere[key].append(value)
        for spec_id, fixed in blocks.items():
            normal, used = list(results(spec_id)), set()
            for key, value in fixed.items():
                for changed in self.variants(key, value, everywhere[key]):
                    with file_with(spec_id, lambda block: block.update({key: changed})):
                        try:
                            differs = any(a != b for a, b in zip(results(spec_id), normal))
                        except SpecError:
                            continue
                    used.add(key)
                    self.assertTrue(differs, "%s: %s = %r runs like %r" % (
                        spec_id, key, changed, value))
            self.assertEqual(used, self.taken(spec_id), spec_id)

    def test_no_value_is_accepted_that_no_file_holds(self):
        blocks = [load_spec(spec_id) for spec_id in SPEC_IDS]
        for block in blocks:
            for key, accepted in frozen._known(block).items():
                if isinstance(accepted, list):
                    self.assertIn(block["fixed"][key], accepted)
                    for value in accepted:
                        self.assertIn(value, [other["fixed"].get(key, "-") for other in blocks
                                              if other["strategy"] == block["strategy"]],
                                      (block["spec_id"], key))

    def test_a_key_that_is_missing_or_unknown_stops(self):
        for spec_id in SPEC_IDS:
            for key in load_spec(spec_id)["fixed"]:
                with file_with(spec_id, lambda block: block.pop(key)):
                    with self.assertRaises(SpecError, msg=(spec_id, key)):
                        run(FLAT, spec(spec_id, FD))
            with file_with(spec_id, lambda block: block.update(new_rule="on")):
                with self.assertRaises(SpecError):
                    run(FLAT, spec(spec_id, FD))

    def test_a_value_of_the_wrong_form_stops(self):
        for spec_id in SPEC_IDS:
            for key, value in load_spec(spec_id)["fixed"].items():
                if isinstance(value, int):
                    wrong = (str(value), float(value), 0, -value, True, None)
                elif is_decimal(value):
                    wrong = ("-1", "1e-2", "+1", ".5", "", None, float(value), [value])
                    if key not in ("A_0", "commission_per_share", "slippage_per_share",
                                   "min_commission_per_order", "slippage"):
                        wrong += ("0",)
                else:
                    continue
                for changed in wrong:
                    with file_with(spec_id, lambda block: block.update({key: changed})):
                        with self.assertRaises(SpecError, msg=(spec_id, key, changed)):
                            run(FLAT, spec(spec_id, FD))

    def test_sizing_agrees_with_the_numbers_it_repeats(self):
        for spec_id, numbers, sizing in (
                ("B2-paper", {"cap": "3"}, "floor(A*min(3, 0.02/sd)/Oday)"),
                ("B2-paper", {"vol_target": "0.01"}, "floor(A*min(4, 0.01/sd)/Oday)"),
                ("B2-exec.text", {"vol_target": "0.01"},
                 "floor(A*min(cap_d, 0.01/sd)/Oday), by side"),
                ("B2-exec.code", {"vol_target": "0.01"},
                 "floor(A*min(cap_d, 0.01/sd)/Oday), by side")):
            normal = list(results(spec_id))
            with file_with(spec_id, lambda block: block.update(numbers, sizing=sizing)):
                self.assertNotEqual(list(results(spec_id)), normal)
            for change in (numbers, {"sizing": sizing}):
                with file_with(spec_id, lambda block: block.update(change)):
                    with self.assertRaises(SpecError):
                        run(FLAT, spec(spec_id, FD))

    def test_figures_from_a_changed_file(self):
        data = long_day(Data([D0]), D0).bar(D0, "10:00", 100, 111, 100, 105)
        change = {"risk_fraction": "0.02", "target_R": "5", "tick": "0.5"}
        with file_with("A1-exec", lambda block: block.update(change)):
            trade, = run_a(data)["trades"]
        # 0.02 of 25000 at a risk of 1; the target five risks away.
        self.assertEqual((trade["shares"], trade["target"], trade["exit_ref"]),
                         (500, 105.0, 105.0))
        self.assertAlmostEqual(trade["R_budget"], 2500 / 500.0)
        with file_with("B1-paper", lambda block: block.update(window=10)):
            out = go(history(), "B1-paper", first=DATES[0])
        self.assertEqual([s["status"] for s in out["sessions"]].count("warmup"), 10)
        self.assertEqual(len(out["decisions"][0]["window_dates"]), 10)

    def test_the_file_is_tested_before_the_run(self):  # AMB-58
        with file_with("A1-exec", lambda block: block.update(tick="x")):
            with self.assertRaises(SpecError):
                run(FLAT, spec("A1-exec", FD, cost=None))
            self.assertEqual(run(FLAT, spec("C1", FD))["refusal"], "unknown_spec")


class SettingsAndManifestFields(unittest.TestCase):
    """IC-94, the items on settings and manifest fields and on keys."""
    LABELS = ("state", "decision", "alternatives_state", "not_built", "defined_in")

    def stops(self, spec_id, change, block="settings"):
        with file_with(spec_id, change, block):
            with self.assertRaises(SpecError):
                run(FLAT, spec(spec_id, FD))

    def runs(self, spec_id, change, block="settings", **changes):
        with file_with(spec_id, change, block):
            return run(FLAT, spec(spec_id, FD, **changes))

    def test_a_label_that_is_not_built_stops(self):
        for spec_id in SPEC_IDS:
            for name, entry in load_spec(spec_id)["settings"].items():
                unknown = entry["not_built"] + ["", "x", None, 1, [], entry["value"] + " "]
                for label in unknown:
                    self.stops(spec_id, lambda s: s[name].update(value=label))
                    self.stops(spec_id, lambda s: s[name]["defined_alternatives"].append(label))
                for wrong in (None, "", entry["value"], {}):
                    self.stops(spec_id, lambda s: s[name].update(defined_alternatives=wrong))

    def test_every_value_that_is_built_can_be_the_files_own(self):
        """The file's own value and an override to it give the same run."""
        for spec_id in ("A1-paper.touch", "A1-exec", "B1-paper", "B2-exec.code"):
            for name, entry in load_spec(spec_id)["settings"].items():
                for label in entry["defined_alternatives"]:
                    asked = run(FLAT, spec(spec_id, FD, overrides={name: label}))
                    others = [x for x in entry["defined_alternatives"] if x != label]
                    own = self.runs(spec_id, lambda s: s[name].update(
                        value=label, defined_alternatives=others + [entry["value"]]))
                    self.assertEqual(own["settings"][name], label)
                    self.assertEqual(dict(own, run=None), dict(asked, run=None))
                    # Not listed any more: refused, and the file still runs.
                    out = self.runs(spec_id, lambda s: s[name].update(defined_alternatives=[]),
                                    overrides={name: label})
                    self.assertEqual(out["refusal"], "setting_not_defined")

    def test_settings_without_an_alternative(self):
        # What `fixed` holds follows the reading, so no run can ask for the other.
        for spec_id, other in (("B1-exec.text", "code"), ("B2-exec.code", "text")):
            self.stops(spec_id, lambda s: s["signal_reading"].update(value=other))
            self.stops(spec_id,
                       lambda s: s["signal_reading"].update(defined_alternatives=[other]))
        for spec_id in ("A-nb2025", "A-nb2026"):  # IC-06; the multiple is taken
            self.stops(spec_id, lambda s: s["target_R"].update(defined_alternatives=["5"]))
            for wrong in ("0", "-1", "1e1", "nan", "Inf", 10):
                self.stops(spec_id, lambda s: s["target_R"].update(value=wrong))
            data, dates = MARKETS["A"][0]
            plain = run(data.build(), spec(spec_id, dates))
            with file_with(spec_id, lambda s: s["target_R"].update(value="3"), "settings"):
                self.assertNotEqual(run(data.build(), spec(spec_id, dates))["trades"],
                                    plain["trades"])

    def test_keys(self):
        for spec_id in SPEC_IDS:
            block = load_spec(spec_id)
            self.stops(spec_id, lambda s: s.update(new_rule=dict(s[min(s)])))
            for name in block["settings"]:
                self.stops(spec_id, lambda s: s.pop(name))
                self.stops(spec_id, lambda s: s[name].update(new="x"))
                for key in self.LABELS + ("value", "defined_alternatives"):
                    self.stops(spec_id, lambda s: s[name].pop(key))
            for name in ("fixed", "settings", "manifest_fields"):
                self.stops(spec_id, lambda c: c.pop(name), None)
                self.stops(spec_id, lambda c: c.update({name: []}), None)
            if spec_id not in EXEC:
                self.stops(spec_id, lambda c: c.update(
                    manifest_fields=load_spec("A1-exec")["manifest_fields"]), None)
                continue
            self.stops(spec_id, lambda c: c.update(manifest_fields=None), None)
            fields = block["manifest_fields"]
            self.stops(spec_id, lambda f: f.update(new={}), "manifest_fields")
            for name in fields:
                self.stops(spec_id, lambda f: f.pop(name), "manifest_fields")
                self.stops(spec_id, lambda f: f[name].update(new="x"), "manifest_fields")
                for key in set(fields[name]) - {"note"}:
                    self.stops(spec_id, lambda f: f[name].pop(key), "manifest_fields")

    def test_labels_and_notes_are_not_read(self):
        for spec_id in SPEC_IDS:
            plain = run(FLAT, spec(spec_id, FD))

            def reword(config):
                fields = config["manifest_fields"] or {}
                for entry in list(config["settings"].values()) + list(fields.values()):
                    entry.update(note="n", state="s", decision=None, alternatives_state="a",
                                 not_built=["b"])
            self.assertEqual(self.runs(spec_id, reword, None), plain)

    def test_margin_scenarios(self):
        def change(**changes):
            return lambda f: f["margin_scenarios"].update(changes)
        table = {"M-1x": ["1.00", "1.00"], "M-maint-ref": ["4.00", "3.33"]}
        data = long_day(Data([D0]), D0, low="99.5")
        for spec_id in EXEC:
            for wrong in (dict(values=["M-1x", "M-maint-ref", "M-broker-written"]),
                          dict(values=["M-1x"]), dict(values="M-1x"), dict(values=[["M-1x"]]),
                          dict(defined_alternatives=["M-paper"]),
                          dict(values=["M-1x", "M-paper"],
                               cap_table={"M-1x": ["1", "1"], "M-paper": ["4", "4"]}),
                          dict(cap_table={"M-1x": ["1.00", "1.00"]}),
                          dict(cap_table=dict(table, **{"M-paper": ["4", "4"]})), dict(cap_table=[]),
                          *(dict(cap_table=dict(table, **{"M-1x": caps})) for caps in (
                              ["1"], ["1", "1", "1"], ["0", "1"], ["1", "-1"], [1, 1], "11",
                              ["1e0", "1"], None))):
                self.stops(spec_id, change(**wrong), "manifest_fields")
            # A file that lists one scenario offers one.
            for name, reason in (("M-1x", None), ("M-maint-ref", "margin_not_defined")):
                out = self.runs(spec_id, change(values=["M-1x"], cap_table={
                    "M-1x": ["1.00", "1.00"]}), "manifest_fields", margin={"scenario": name})
                self.assertEqual(out.get("refusal"), reason)
        # The caps are taken: 25000 · 0.4 / 100, where the risk allows 250.
        with file_with("A1-exec", change(cap_table=dict(table, **{"M-1x": ["0.4", "1"]})),
                       "manifest_fields"):
            trade, = run_a(data, margin={"scenario": "M-1x"})["trades"]
        self.assertEqual(trade["shares"], 100)

    def test_cost_model(self):
        def change(**changes):
            return lambda f: f["cost_model"].update(changes)
        grid = {"scenario": "Grid", "s_in": "0.01", "s_out": "0.01", "s_stop": "0.01",
                "c": "0.005"}
        names = ["Gross", "Paper cost", "S1", "S2"]
        for spec_id in EXEC:
            for wrong in (dict(value="CM-quote"), dict(value="EQ"), dict(value=None),
                          dict(scenarios=names + ["EQ"]), dict(scenarios=names + ["Grid"]),
                          dict(scenarios="Gross"), dict(scenarios=None),
                          dict(defined_alternatives=["Grid"]),
                          dict(defined_alternatives=["CM-quote"]),
                          dict(defined_alternatives=None)):
                self.stops(spec_id, change(**wrong), "manifest_fields")
            for name in names:  # a scenario that the file does not list is refused
                out = self.runs(spec_id, change(scenarios=[n for n in names if n != name]),
                                "manifest_fields", cost={"scenario": name})
                self.assertEqual(out["refusal"], "cost_not_defined")
            self.assertEqual(run(FLAT, spec(spec_id, FD, cost=grid))["status"], "completed")
            out = self.runs(spec_id, change(defined_alternatives=[]), "manifest_fields", cost=grid)
            self.assertEqual(out["refusal"], "cost_not_defined")


class LevelsBeforeAnExitInTheEntrysBar(unittest.TestCase):
    """IC-83, the conditions on Strategy A in 7a and 7b, and the last sentence:
    no price for a fill at or beyond the stop with no later bar."""

    def test_carried_only_when_the_bar_reached_no_level(self):
        # (bar, type, price): entered at the open; stop 99 or 101, target 110 or 90.
        cases = {1: [(("100", "100.4", "99.5", "100.2"), "scheduled", 100.2),
                     (("100", "100.4", "99", "100.2"), "stop", 99.0),
                     (("100", "110.01", "99.5", "100.2"), "target", 110.0),
                     (("99", "100", "98", "99.5"), None, None),
                     (("98.5", "100", "98", "99.5"), None, None)],
                 -1: [(("100", "100.5", "99.6", "99.8"), "scheduled", 99.8),
                      (("100", "101", "99.6", "99.8"), "stop", 101.0),
                      (("100", "100.5", "89.99", "99.8"), "target", 90.0),
                      (("101", "102", "100", "100.5"), None, None),
                      (("101.5", "102", "100", "100.5"), None, None)]}
        for (day, side), last_bar in itertools.product(((long_day, 1), (short_day, -1)),
                                                       (False, True)):
            for bar, kind, price in cases[side]:
                data = day(Data([D0]), D0)
                entry = "15:59" if last_bar else "09:36"
                if last_bar:  # 7b
                    data.drop(D0, "09:36", "15:58", "G-notrade")
                else:         # 7a
                    data.drop(D0, "09:37", "15:59", "G-notrade")
                out = run_a(data.bar(D0, entry, *bar),
                            overrides={"lifetime_rule": "SG-nextbar"})
                (trade,), session = out["trades"], out["sessions"][0]
                case = (side, last_bar, bar)
                self.assertEqual((trade["entry_bar"], trade["exit_type"], trade["exit_ref"]),
                                 (entry, kind, price), case)
                self.assertEqual(trade["exit_bar"], entry if kind else None, case)
                self.assertEqual(session["status"], "priced" if kind else "unpriced", case)
                self.assertEqual("scheduled_exit_carried" in trade["flags"],
                                 kind == "scheduled" and not last_bar, case)
                if kind is None:
                    self.assertEqual((session["unpriced_context"], session["flags"], trade["net"],
                                      trade["adv_exit_ref"]),
                                     (["fill_reference"], ["data_quality_unresolved",
                                                           "filled_through_stop"], None, None))

    def test_reached_means_by_the_files_own_test(self):
        """The fill bar's high (low) at the target, one tick beyond it, and one
        cent short of it, with no bar after it."""
        files = [("A1-paper.touch", None, "09:35", "at"), ("A2-paper.touch", None, "09:35", "at"),
                 ("A1-paper.through", None, "09:35", "beyond"),
                 ("A2-paper.through", None, "09:35", "beyond"),
                 ("A1-exec", "E0", "09:35", "beyond"), ("A1-exec", "E1", "09:36", "beyond"),
                 ("A2-exec", "E2", "09:37", "beyond")]
        extremes = {1: {"short": "109.99", "at": "110.00", "beyond": "110.01"},
                    -1: {"short": "90.01", "at": "90.00", "beyond": "89.99"}}
        for (spec_id, level, entry, needed), (day, side) in itertools.product(
                files, ((long_day, 1), (short_day, -1))):
            for where, extreme in extremes[side].items():
                data = day(Data([D0]), D0).drop(
                    D0, "%02d:%02d" % divmod(mins(entry) + 1, 60), "15:59", "G-notrade")
                high, low = (extreme, "99.5") if side == 1 else ("100.5", extreme)
                data.bar(D0, entry, "100", high, low, "100.25")
                trade, = run_a(data, spec_id, entry_level=level)["trades"]
                target = where == "beyond" or where == needed
                self.assertEqual(
                    (trade["entry_bar"], trade["exit_bar"], trade["exit_type"], trade["exit_ref"],
                     "scheduled_exit_carried" in trade["flags"]),
                    (entry, entry, "target", 100.0 + side * 10, False) if target else
                    (entry, entry, "scheduled", 100.25, True), (spec_id, level, side, where))


class OpenPointsOfSection15(unittest.TestCase):
    """The readings built for IC-91 (second half), IC-17 and IC-93."""

    def test_ic_91_a_bar_in_the_last_minute_before_the_halt(self):
        for start, end in (("15:59:20", None), ("15:59:59", "16:30:00"), ("15:59:00", None)):
            for spec_id, level in (("A1-exec", "E0"), ("A1-exec", "E1"), ("A2-exec", "E2"),
                                   ("A1-paper.touch", None)):
                data = long_day(Data([D0]), D0).bar(D0, "15:59", 100, 101, 100, "100.5")
                plain = run_a(data, spec_id, entry_level=level)
                out = run_a(data.halt(D0, start, end), spec_id, entry_level=level)
                self.assertEqual(out, plain)
                trade, = out["trades"]
                self.assertEqual((trade["exit_bar"], trade["exit_ref"], trade["flags"],
                                  out["sessions"][0]["status"]),
                                 ("15:59", 100.5, ["scheduled_exit_approx"] if level else [],
                                  "priced"))
            data = history().flat(T, "15:29", "15:58", "102")
            for spec_id in ("B1-paper", "B1-exec.text", "B1-exec.code"):
                plain = go(data, spec_id)
                data.halts = []
                out = go(data.halt(T, start, end), spec_id)
                self.assertEqual(out, plain)
                self.assertEqual(out["trades"][-1]["flags"],
                                 ["scheduled_exit_approx"] if "exec" in spec_id else [])

    def test_ic_17_the_end_of_a_halt_counts_from_the_recorded_time(self):
        # E1: the decision is 1.5 s after 09:35:00; the feed delay is 1 s.
        for start, end, sent in (
                ("09:34:10", "09:35:01", True),    # over, not yet heard of: sent
                ("09:34:10", "09:35:01.5", True),  # over at the decision itself
                ("09:34:10", "09:35:02", False),
                ("09:35:00.5", "09:35:30", False),  # its notice arrives at the decision
                ("09:35:00.6", "09:35:30", True)):
            out = run_a(long_day(Data([D0]), D0).halt(D0, start, end))
            self.assertEqual(len(out["trades"]), int(sent), (start, end))
            self.assertEqual("no_order_halt" in out["sessions"][0]["flags"], not sent)
            if sent:  # the price is the ordinary one
                self.assertEqual(out["trades"][0]["entry_ref"], 100.0)

    def test_ic_93_the_adverse_price_can_be_the_entrys_own(self):
        cost = {"cost": {"s_in": "0.01", "s_out": "0.02", "s_stop": "0.03", "c": "0.005"}}
        for day, side, fill, nxt, adverse in (
                (long_day, 1, ("98.9", "99.4", "98.9", "99.3"), "99.1", 98.9),
                (long_day, 1, ("98.9", "99.4", "98.9", "99.3"), "98.9", 98.9),
                (long_day, 1, ("98.9", "99.4", "98.9", "99.3"), "98.5", 98.5),
                (long_day, 1, ("98.9", "99.4", "98.8", "99.3"), "99.1", 98.8),
                (short_day, -1, ("101.1", "101.1", "100.6", "100.7"), "100.9", 101.1),
                (short_day, -1, ("101.1", "101.1", "100.6", "100.7"), "101.4", 101.4)):
            data = day(Data([D0]), D0).bar(D0, "09:36", *fill)
            data.bar(D0, "09:37", nxt, "103", "97", nxt)
            trade, = run_a(data, test_inputs=cost)["trades"]
            self.assertEqual((trade["side"], trade["exit_type"], trade["exit_ref"],
                              trade["adv_exit_ref"]), (side, "through_stop", float(nxt), adverse))
            self.assertAlmostEqual(trade["adv_exit_price"], adverse - side * 0.03)
            self.assertAlmostEqual(
                trade["adv_net"],
                trade["shares"] * (side * (trade["adv_exit_price"] - trade["entry_price"]) - 0.01))


if __name__ == "__main__":
    unittest.main()
