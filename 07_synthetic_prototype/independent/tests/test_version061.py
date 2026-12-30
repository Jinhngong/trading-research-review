"""Version 0.6.1 of the text: a second source that cannot be used (IC-63), the
volume test (IC-80), one label in one state, the keys outside the three blocks
and the order (IC-94), and the last items of IC-83.  Expected figures are worked
by hand from the text."""

import copy
import itertools
import unittest

from independent import InputError, SpecError, run
from independent.config import SPEC_IDS, load_spec
from independent.tests.synth import Data, spec
from independent.tests.test_a import D, D0, D1, long_day, short_day
from independent.tests.test_b import DATES, T, history
from independent.tests.test_conventions import run_a
from independent.tests.test_input_and_files import EXEC, FD, FLAT, file_with
from independent.tests.test_version06 import entry_day, gap, run_entry

INVALID_VOLUMES = (0, -1, -1000, 1.5, 1000.0, 1e3, float("nan"), float("inf"), True, False,
                   "1000", "", None, [], [1000], {})
ONE_OF_EACH = ("A1-paper.touch", "A-nb2025", "A2-exec", "B2-paper", "B2-code-py",
               "B1-exec.code")
UNUSABLE = ((True, True), (True, False), (False, False))  # adjusted, convention_proof


def second(rows, adjusted=False, proof=True):
    return {"adjusted": adjusted, "convention_proof": proof, "rows": rows}


def market(spec_id):
    if spec_id[0] == "A":
        return long_day(long_day(Data(D[:2]), D0), D1), D[:2], D1
    return history(), DATES, DATES[16]


class Volumes(unittest.TestCase):
    """IC-80, kind by kind, in every source."""

    # In the session, before it, after it, and on days that are no session.
    PLACES = ((FD[1], "10:00"), (FD[1], "08:15"), (FD[1], "16:30"), ("2099-01-04", "10:00"),
              ("2098-06-01", "10:00"))

    def stops(self, built, spec_id):
        with self.assertRaises(InputError):
            run(built, spec(spec_id, FD))

    def test_primary_and_usable_second_source(self):
        for volume, (date, time) in itertools.product(INVALID_VOLUMES, self.PLACES):
            row = [date, time, "100", "100", "100", "100", volume]
            for spec_id in ONE_OF_EACH:
                built = copy.deepcopy(FLAT)
                built["primary"] = sorted(
                    [r for r in built["primary"] if r[:2] != row[:2]] + [row],
                    key=lambda r: r[:2])
                self.stops(built, spec_id)
                # The primary source has the minute or not: every row is tested.
                self.stops(dict(FLAT, second=second([row])), spec_id)

    def test_a_volume_above_zero(self):
        for volume in (1, 10 ** 30):
            rows = [[FD[1], "10:00", "100", "100", "100", "100", volume]]
            for spec_id in ONE_OF_EACH:
                self.assertEqual(run(dict(FLAT, second=second(rows)), spec(spec_id, FD))
                                 ["status"], "completed")

    def test_source_that_cannot_be_used(self):
        for spec_id in ONE_OF_EACH:
            plain = run(FLAT, spec(spec_id, FD))
            for volume, (date, time), (adjusted, proof) in itertools.product(
                    INVALID_VOLUMES, self.PLACES, UNUSABLE):
                rows = [[date, time, "100", "100", "100", "100", volume]]
                self.assertEqual(run(dict(FLAT, second=second(rows, adjusted, proof)),
                                     spec(spec_id, FD)), plain, (spec_id, volume, adjusted))


class SourceThatCannotBeUsed(unittest.TestCase):
    """IC-63: the output is the one with `second` set to null."""

    # Rows in no form at all.
    ROWS = (None, "rows", 7, {}, {"a": 1}, [None], [7], ["row"], [[]], [[1, 2]], [{"date": 1}],
            [[None] * 7], [["2099-01-05", "25:99", "x", 1, None, [], "v"]],
            [["2099-01-05", 600, "100", "100", "100", "100", 1000, "more"]])

    def test_nothing_in_its_rows_is_looked_at(self):
        for spec_id in SPEC_IDS:
            plain = run(FLAT, spec(spec_id, FD))
            for rows, (adjusted, proof) in itertools.product(self.ROWS, UNUSABLE):
                source = second(rows, adjusted, proof)
                self.assertEqual(run(dict(FLAT, second=source), spec(spec_id, FD)), plain)
            self.assertEqual(run(dict(FLAT, second={"adjusted": True, "convention_proof": True}),
                                 spec(spec_id, FD)), plain)

    def test_the_same_row_in_a_usable_and_in_an_unusable_source(self):
        """An invalid price stops nothing.  It turns G-notrade into G-data when
        the source can be used (IC-92), and does nothing when it cannot."""
        for spec_id in SPEC_IDS:
            data, dates, date = market(spec_id)
            time = "09:36" if spec_id[0] == "A" else "10:29"  # a bar that is read
            data.drop(date, time, name="G-notrade")
            for bar in (("NaN", "101", "99", "100"), ("100", "101", "99", "0"),
                        ("100", "101", "99", "101.01"), ("98", "101", "99", "100"),
                        ("100", "101", "99", "1e2")):
                for volume in (1000, 0):
                    row = [date, time] + list(bar) + [volume]
                    built = copy.deepcopy(data.build())
                    built["second"] = None
                    nothing = run(built, spec(spec_id, dates))
                    for adjusted, proof in UNUSABLE:
                        built["second"] = second([row], adjusted, proof)
                        self.assertEqual(run(built, spec(spec_id, dates)), nothing)
                    built["second"] = second([row])
                    if volume == 0:
                        with self.assertRaises(InputError):
                            run(built, spec(spec_id, dates))
                        continue
                    out = run(built, spec(spec_id, dates))
                    built["second"] = None
                    next(g for g in built["gaps"] if g[:2] == row[:2])[2] = "G-data"
                    self.assertEqual(out, run(built, spec(spec_id, dates)), (spec_id, bar))
                    if "nb" not in spec_id:  # a notebook knows no class
                        self.assertNotEqual(out, nothing, (spec_id, bar))

    def test_a_good_bar_of_an_unusable_source(self):
        for spec_id in SPEC_IDS:
            data, dates, date = market(spec_id)
            data.drop(date, "09:30", name="G-data")
            built = data.build()
            built["second"] = None
            nothing = run(built, spec(spec_id, dates))
            row = [date, "09:30", "100", "101", "99", "100", 1000]
            for adjusted, proof in UNUSABLE:
                built["second"] = second([row], adjusted, proof)
                self.assertEqual(run(built, spec(spec_id, dates)), nothing)
            built["second"] = second([row])
            self.assertNotEqual(run(built, spec(spec_id, dates)), nothing)


class OneLabelOneState(unittest.TestCase):
    """IC-94, second item, on copies of the specification files."""

    def stops(self, spec_id, change, block="settings"):
        with file_with(spec_id, change, block):
            with self.assertRaises(SpecError):
                run(FLAT, spec(spec_id, FD))

    def runs(self, spec_id, change, block="settings", **changes):
        with file_with(spec_id, change, block):
            return run(FLAT, spec(spec_id, FD, **changes))

    @staticmethod
    def spellings(label):
        """Labels with the same name: capitals, and text after a comma."""
        name = label.split(",")[0]
        return {label, name, name.upper(), name.lower(), name + ", in another sense",
                name.swapcase() + ","}

    def test_settings(self):
        for spec_id in SPEC_IDS:
            for name, entry in load_spec(spec_id)["settings"].items():
                own, alternatives = entry["value"], entry["defined_alternatives"]
                self.stops(spec_id,
                           lambda s: s[name]["defined_alternatives"].append(own))
                for label in [own] + alternatives:
                    for spelling in self.spellings(label):
                        self.stops(spec_id, lambda s: s[name]["not_built"].append(spelling))
                        self.stops(spec_id, lambda s: s[name].update(not_built=[spelling]))

    def test_margin_scenarios(self):
        for spec_id in EXEC:
            for label in load_spec(spec_id)["manifest_fields"]["margin_scenarios"]["values"]:
                self.stops(spec_id, lambda f: f["margin_scenarios"]["defined_alternatives"]
                           .append(label), "manifest_fields")
                for spelling in self.spellings(label):
                    self.stops(spec_id, lambda f: f["margin_scenarios"]["not_built"]
                               .append(spelling), "manifest_fields")

    def test_cost_model(self):
        for spec_id in EXEC:
            cost = load_spec(spec_id)["manifest_fields"]["cost_model"]
            for label in cost["scenarios"] + [cost["value"]]:
                self.stops(spec_id, lambda f: f["cost_model"]["defined_alternatives"]
                           .append(label), "manifest_fields")
            for label in cost["scenarios"] + [cost["value"]] + cost["defined_alternatives"]:
                for spelling in self.spellings(label):
                    self.stops(spec_id, lambda f: f["cost_model"]["not_built"].append(spelling),
                               "manifest_fields")
            grid, = cost["defined_alternatives"]
            self.stops(spec_id, lambda f: f["cost_model"]["scenarios"].append(grid),
                       "manifest_fields")

    def test_a_label_in_one_place_only_contradicts_nothing(self):
        for spec_id in ("A1-exec", "B2-paper"):
            for name, entry in load_spec(spec_id)["settings"].items():
                plain = run(FLAT, spec(spec_id, FD))
                for label in entry["defined_alternatives"]:
                    # Moved to `not_built`: the file runs and a run cannot ask for it.
                    def move(settings):
                        settings[name]["defined_alternatives"].remove(label)
                        settings[name]["not_built"].append(label)
                    self.assertEqual(self.runs(spec_id, move), plain)
                    out = self.runs(spec_id, move, overrides={name: label})
                    self.assertEqual(out["refusal"], "setting_not_defined")
                # The label of another setting, a longer name, a list without labels.
                for not_built in (["another rule"], [entry["value"] + " later"], []):
                    self.assertEqual(self.runs(
                        spec_id, lambda s: s[name].update(not_built=not_built)), plain)
                for wrong in (None, "x", {}, [None], [1], [["x"]]):
                    self.stops(spec_id, lambda s: s[name].update(not_built=wrong))
        # Inside one setting only: `strict` of pc_rule under another setting.
        out = self.runs("B2-paper", lambda s: s["window_rule"]["not_built"].append("strict"))
        self.assertEqual(out["status"], "completed")

    def test_a_run_that_asks_for_a_label_that_is_not_built(self):
        for spec_id in SPEC_IDS:
            block = load_spec(spec_id)
            for name, entry in block["settings"].items():
                for label in entry["not_built"]:
                    out = run(FLAT, spec(spec_id, FD, overrides={name: label}))
                    self.assertEqual(out["refusal"], "setting_not_defined")
            fields = block["manifest_fields"]
            if fields:
                for label in fields["margin_scenarios"]["not_built"]:
                    out = run(FLAT, spec(spec_id, FD, margin={"scenario": label}))
                    self.assertEqual(out["refusal"], "margin_not_defined")
                for label in fields["cost_model"]["not_built"]:
                    out = run(FLAT, spec(spec_id, FD, cost={"scenario": label}))
                    self.assertEqual(out["refusal"], "cost_not_defined")

    def test_a_scenario_in_the_other_list(self):
        """IC-94, the item of that name: it runs, and a run can ask for it."""
        grid = {"scenario": "Grid", "s_in": "0.01", "s_out": "0.01", "s_stop": "0.01",
                "c": "0.005"}

        def move(fields):
            margin, cost = fields["margin_scenarios"], fields["cost_model"]
            margin.update(values=["M-1x"], defined_alternatives=["M-maint-ref"])
            cost.update(scenarios=["Gross"] + cost["defined_alternatives"],
                        defined_alternatives=["S1"])
        for changes in ({"margin": {"scenario": "M-maint-ref"}}, {"cost": grid},
                        {"cost": {"scenario": "S1"}}):
            self.assertEqual(self.runs("A1-exec", move, "manifest_fields", **changes),
                             run(FLAT, spec("A1-exec", FD, **changes)))
        out = self.runs("A1-exec", move, "manifest_fields", cost={"scenario": "S2"})
        self.assertEqual(out["refusal"], "cost_not_defined")

    def test_the_cap_table_names_the_scenarios_of_both_lists(self):
        for spec_id in EXEC:
            table = load_spec(spec_id)["manifest_fields"]["margin_scenarios"]["cap_table"]
            one = {"M-1x": table["M-1x"]}
            lists = dict(values=["M-1x"], defined_alternatives=["M-maint-ref"])
            asked = {"margin": {"scenario": "M-1x"}}  # every file below lists it
            plain = run(FLAT, spec(spec_id, FD, **asked))
            self.assertEqual(plain["status"], "completed")
            for fields, stops in (
                    (dict(lists, cap_table=table), False), (dict(lists, cap_table=one), True),
                    (dict(lists, defined_alternatives=[], cap_table=one), False),
                    (dict(lists, defined_alternatives=[], cap_table=table), True),
                    (dict(lists, values=["M-1x", "M-1x"], cap_table=table), False)):
                def change(block):
                    block["margin_scenarios"].update(fields)
                if stops:
                    self.stops(spec_id, change, "manifest_fields")
                else:
                    self.assertEqual(
                        self.runs(spec_id, change, "manifest_fields", **asked), plain)

    def test_names_and_the_exact_spelling(self):
        """IC-94: names serve the test for contradictions only, and a label that
        stands twice in one list is no contradiction."""
        for change in (lambda s: s["equity_rule"].update(value="COMPOUND"),
                       lambda s: s["equity_rule"].update(value="compound, as in the paper"),
                       lambda s: s["equity_rule"].update(defined_alternatives=["FRE"])):
            self.stops("A1-exec", change)
        out = run(FLAT, spec("A1-exec", FD, overrides={"equity_rule": "FRE"}))
        self.assertEqual(out["refusal"], "setting_not_defined")
        out = self.runs("A1-exec",
                        lambda s: s["equity_rule"].update(defined_alternatives=["fre", "fre"]))
        self.assertEqual(out["status"], "completed")


class OutsideTheThreeBlocks(unittest.TestCase):
    """IC-94: the other keys of a file are compared with nothing."""

    def test_other_keys(self):
        other = {"spec_id": "B0-paper", "strategy": "B", "family": "code",
                 "instrument": "SPY", "run_class": "x", "register": None,
                 "fixed_follows_setting": {"A_0": "pc_rule"}, "label": 1,
                 "rule_modules": [], "gate": "S5", "spec_version": "9",
                 "fixed_state": "OPEN"}
        for spec_id in SPEC_IDS:
            plain = run(FLAT, spec(spec_id, FD))
            for change in [lambda c: c.update(other), lambda c: c.update(new_key=1),
                           lambda c: [c.pop(key) for key in other]]:
                with file_with(spec_id, change, None):
                    self.assertEqual(run(FLAT, spec(spec_id, FD)), plain, spec_id)

    def test_a_block_that_does_not_fit_the_id_stops(self):
        for spec_id, other in (("A1-exec", "A1-paper.touch"), ("B1-paper", "B2-paper"),
                               ("B1-exec.text", "A1-exec"), ("B2-code-py", "B0-paper")):
            with file_with(other, lambda c: None, None):
                foreign = load_spec(other)

            def swap(config):
                config.update({k: foreign[k] for k in ("fixed", "settings", "manifest_fields")})
            with file_with(spec_id, swap, None):
                with self.assertRaises(SpecError):
                    run(FLAT, spec(spec_id, FD))


class DamagedFileFirst(unittest.TestCase):
    """IC-94, "Order"."""

    REFUSED = ({"new_field": 1}, {"overrides": {"equity_rule": "x"}}, {"overrides": 7},
               {"entry_level": "E9"}, {"margin": {"scenario": "M-paper"}},
               {"cost": {"scenario": "EQ"}})
    DAMAGES = ((lambda c: c["fixed"].update(A_0="x")), (lambda c: c["fixed"].pop("A_0")),
               (lambda c: c.pop("settings")),
               (lambda c: [e["not_built"].append(e["value"]) for e in c["settings"].values()]),
               (lambda c: c["settings"].update(new_rule={})))

    def test_a_run_that_would_be_refused(self):
        for spec_id in SPEC_IDS:
            for changes in self.REFUSED:
                self.assertEqual(run(FLAT, dict(spec(spec_id, FD), **changes))["status"],
                                 "refused")
            for damage in self.DAMAGES:
                with file_with(spec_id, damage, None):
                    for changes in self.REFUSED:
                        with self.assertRaises(SpecError):
                            run(FLAT, dict(spec(spec_id, FD), **changes))
                    with self.assertRaises(SpecError):
                        run(FLAT, spec(spec_id, FD), {"new_input": 1})
                    with self.assertRaises(SpecError):  # and before the data
                        run({}, spec(spec_id, FD))
                    # There is no file for this one.
                    self.assertEqual(run(FLAT, dict(spec(spec_id, FD), spec_id="C1"))["refusal"],
                                     "unknown_spec")


class EntryBarWithFourEqualPrices(unittest.TestCase):
    """IC-83, "What a bar cannot show": treated like any other bar.  The two
    prices are equal and the trade loses its costs."""

    COST = {"cost": {"s_in": "0.01", "s_out": "0.02", "s_stop": "0.03", "c": "0.005"}}

    def test_strategy_a(self):
        for day, side in ((long_day, 1), (short_day, -1)):
            for entry, gone in (("09:36", ("09:37", "15:59")), ("15:59", ("09:36", "15:58"))):
                data = day(Data([D0]), D0).drop(D0, gone[0], gone[1], "G-notrade")
                data.bar(D0, entry, "100", "100", "100", "100")
                trade, = run_a(data, overrides={"lifetime_rule": "SG-nextbar"},
                               test_inputs=self.COST)["trades"]
                self.assertEqual((trade["side"], trade["entry_bar"], trade["exit_bar"],
                                  trade["entry_ref"], trade["exit_ref"], trade["exit_type"]),
                                 (side, entry, entry, 100.0, 100.0, "scheduled"))
                self.assertAlmostEqual(trade["result_per_share"], -(0.01 + 0.02 + 0.01))

    def test_strategy_b(self):
        paper = {"overrides": {"lifetime_rule": "SG-nextbar"}}
        s1 = dict(paper, cost={"scenario": "S1"})
        for spec_id, level, bar, gone, changes, price, costs in (
                # 7a, entered at an open and at a close
                ("B1-exec.text", "E1", "15:31", ("15:32", "15:59"), s1, "102", 0.027),
                ("B1-paper", None, "15:29", ("15:30", "15:59"), paper, "102", 0.009),
                # 7b
                ("B1-exec.code", "E1", "15:59", ("15:31", "15:58"), s1, "102", 0.027),
                ("B1-paper", None, "15:59", ("15:29", "15:58"), paper, "102", 0.009)):
            data, date, _ = entry_day(spec_id, bar)
            if spec_id == "B1-paper" and bar == "15:59":
                # The decision price is carried, and the order finds no bar.
                data.flat(date, "15:28", "15:28", "102")
            data.bar(date, bar, price, price, price, price)
            gap(data, date, gone[0], gone[1], "G-notrade")
            trade, = run_entry(data, spec_id, level, **changes)["trades"]
            self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["exit_type"]),
                             (bar, bar, "scheduled"), (spec_id, bar))
            self.assertEqual((trade["entry_ref"], trade["exit_ref"]), (float(price),) * 2)
            self.assertAlmostEqual(trade["result_per_share"], -costs)
        # 7c: the order sent at 10:00 fills in 10:29, and the decision at 10:30
        # closes at the same price.
        data = history().flat(T, "09:58", "09:58", "102")
        gap(data, T, "09:59", "10:28", "G-notrade")
        data.bar(T, "10:29", "100.5", "100.5", "100.5", "100.5")
        trade, = run_entry(data, "B1-paper", None, **paper)["trades"]
        self.assertEqual((trade["entry_bar"], trade["exit_bar"], trade["exit_type"],
                          trade["entry_ref"], trade["exit_ref"]),
                         ("10:29", "10:29", "signal", 100.5, 100.5))
        self.assertAlmostEqual(trade["result_per_share"], -0.009)


if __name__ == "__main__":
    unittest.main()
