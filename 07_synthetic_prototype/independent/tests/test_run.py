"""Refusals, the shape of the output, and all nineteen files together."""

import copy
import json
import random
import time
import unittest

from independent import InputError, run
from independent.cell import figures
from independent.config import SPEC_IDS, load_spec
from independent.timeutil import stamp
from independent.tests.synth import Data, spec, weekdays
from fractions import Fraction

D = weekdays(2)
DATA = Data(D).build()
GRID = {"scenario": "Grid", "s_in": "0.01", "s_out": "0.01", "s_stop": "0.03", "c": "0.0035"}


def random_market(n, seed=3):
    rng = random.Random(seed)
    dates = weekdays(n)
    data = Data(dates)
    level = 40000
    for d in dates:
        for m in data.bars[d]:
            o = level + rng.randint(-6, 6)
            c = o + rng.randint(-12, 12)
            h, l = max(o, c) + rng.randint(0, 6), min(o, c) - rng.randint(0, 6)
            data.bars[d][m] = ["%d.%02d" % divmod(x, 100) for x in (o, h, l, c)] + [
                rng.randint(1, 90000)]
            level = c
    return dates, data


class Refusals(unittest.TestCase):
    def reason(self, spec_id, **changes):
        out = run(DATA, spec(spec_id, D, **changes))
        if out["status"] == "completed":
            return None
        self.assertEqual(set(out), {"label", "status", "refusal", "settings"})
        return out["refusal"]

    def test_reasons(self):
        delays = {"feed": "1", "wait": "0", "proc": "0", "tx": "0"}
        cases = [
            ("C1-paper", {}, "unknown_spec"),
            ("A1-exec", {"colour": 1}, "unknown_field"),
            ("A1-exec", {"overrides": {"pc_rule": "strict"}}, "setting_not_defined"),
            ("B1-paper", {"overrides": {"window_rule": "W-partial"}}, "setting_not_defined"),
            ("B2-paper", {"overrides": {"vol_window_rule": "V-span"}}, "setting_not_defined"),
            ("A1-paper.touch", {"overrides": {"paper_gap_rule": "rows present"}},
             "setting_not_defined"),
            ("A1-paper.touch", {"overrides": {"target_R": "10"}}, "setting_not_defined"),
            ("A1-paper.touch", {"overrides": {"A_0": "much"}}, "setting_not_defined"),
            ("B1-exec.text", {"overrides": {"signal_reading": "code"}}, "setting_not_defined"),
            ("B1-exec.text", {"entry_level": "E2"}, "entry_level_not_defined"),
            ("A1-exec", {"entry_level": "EQ"}, "entry_level_not_defined"),
            ("A1-exec", {"entry_level": None}, "entry_level_not_defined"),
            ("A1-exec", {"delays": dict(delays, feed="0")}, "delay_condition"),
            ("A1-exec", {"delays": dict(delays, feed="60")}, "delay_condition"),
            ("A1-exec", {"delays": dict(delays, feed="2", wait="-1")}, "delay_condition"),
            ("A1-exec", {"lambda_stop": "0"}, "delay_condition"),
            ("A1-exec", {"margin": {"scenario": "M-broker-written"}}, "margin_not_defined"),
            ("A1-exec", {"margin": {"scenario": "M-paper"}}, "margin_not_defined"),
            ("A1-exec", {"cost": {"scenario": "EQ"}}, "cost_not_defined"),
            ("A1-exec", {"cost": None}, "cost_not_defined"),
            ("A1-exec", {"cost": dict(GRID, s_out="-0.01")}, "cost_not_defined"),
            ("A1-exec", {"cost": dict(GRID, c="NaN")}, "cost_not_defined"),
            ("A1-exec", {"cost": {"scenario": "Grid", "s_in": "0"}}, "cost_not_defined"),
        ]
        for spec_id, changes, reason in cases:
            self.assertEqual(self.reason(spec_id, **changes), reason, (spec_id, changes))

    def test_accepted(self):
        zero = dict.fromkeys(("feed", "wait", "proc", "tx"), "0")
        self.assertIsNone(self.reason("A1-exec", entry_level="E0", delays=zero))
        self.assertIsNone(self.reason("A1-exec", delays=dict(zero, tx="59.999")))
        self.assertIsNone(self.reason("A1-exec", overrides={"lifetime_rule": "F-AX3"}))
        self.assertIsNone(self.reason("A-nb2025", overrides={"target_R": "10"}))
        self.assertIsNone(self.reason("A1-exec", cost=GRID))

    def test_order_of_tests(self):
        self.assertEqual(self.reason("A1-exec", cost=None, margin=None, delays=None,
                                     overrides={"x": "y"}), "setting_not_defined")
        self.assertEqual(self.reason("A1-exec", cost=None, margin=None), "margin_not_defined")

    def test_every_setting_of_every_file(self):
        """Each default and alternative runs; each NOT BUILT value is refused."""
        for spec_id in SPEC_IDS:
            for name, entry in load_spec(spec_id)["settings"].items():
                for value in [entry["value"]] + entry["defined_alternatives"]:
                    out = run(DATA, spec(spec_id, D, overrides={name: value}))
                    self.assertEqual(out["status"], "completed", (spec_id, name, value))
                    self.assertEqual(out["settings"][name], value)
                for value in entry["not_built"]:
                    self.assertEqual(self.reason(spec_id, overrides={name: value}),
                                     "setting_not_defined")

    def test_specs_dir_override(self):
        import os
        import tempfile
        from independent.config import specs_dir
        with open(os.path.join(specs_dir(), "A1-paper.touch.md")) as handle:
            text = handle.read().replace('"A_0": "25000"', '"A_0": "777"')
        with tempfile.TemporaryDirectory() as folder:
            with open(os.path.join(folder, "A1-paper.touch.md"), "w") as handle:
                handle.write(text)
            os.environ["SPECS_DIR"] = folder
            try:
                out = run(DATA, spec("A1-paper.touch", D))
            finally:
                del os.environ["SPECS_DIR"]
        self.assertEqual(out["sessions"][0]["A"], 777.0)

    def test_loader_refuses_a_volume(self):
        for volume in (0, -1, 1.5):
            data = copy.deepcopy(DATA)
            data["primary"][5][6] = volume
            with self.assertRaises(InputError):
                run(data, spec("A1-paper.touch", D))


class Output(unittest.TestCase):
    def test_stamps(self):
        self.assertEqual([stamp(Fraction(x)) for x in ("34500", "34501.5", "34500.0625")],
                         ["09:35:00", "09:35:01.5", "09:35:00.0625"])

    def test_figures(self):
        got = figures([Fraction(1, 10), Fraction(-1, 5), Fraction(0)], additive=False)
        self.assertAlmostEqual(got["total_return"], 1.1 * 0.8 - 1)
        self.assertAlmostEqual(got["max_drawdown"], 0.2)
        mean, var = -0.1 / 3, ((0.1 + 0.1 / 3) ** 2 + (-0.2 + 0.1 / 3) ** 2
                               + (0.1 / 3) ** 2) / 2
        self.assertAlmostEqual(got["ann_vol"], (var * 252) ** 0.5)
        self.assertAlmostEqual(got["sharpe"], mean / var ** 0.5 * 252 ** 0.5)
        got = figures([Fraction(1, 10), Fraction(-1, 5)], additive=True)
        self.assertAlmostEqual(got["total_return"], -0.1)
        self.assertAlmostEqual(got["max_drawdown"], 0.2 / 1.1)
        self.assertIsNone(figures([Fraction(1, 10)] * 3, False)["ann_vol"])
        self.assertIsNone(figures([Fraction(1, 10)], False)["sharpe"])

    def test_all_files_on_random_bars(self):
        dates, data = random_market(24)
        rng = random.Random(11)
        for d in dates:  # scattered gaps of every class
            for _ in range(3):
                name = rng.choice(["G-notrade", "G-notrade", "G-notrade", "G-data", None])
                if rng.random() < 0.25:
                    data.drop(d, "%02d:%02d" % (rng.randint(10, 14), rng.randint(0, 59)),
                              name=name)
        built = data.build()
        before = copy.deepcopy(built)
        for spec_id in SPEC_IDS:
            run_spec = spec(spec_id, dates)
            kept = copy.deepcopy(run_spec)
            out = run(built, run_spec)
            self.assertEqual((built, run_spec), (before, kept), "inputs changed")
            json.dumps(out, allow_nan=False)
            self.assertEqual(out, run(built, run_spec))
            self.assertEqual(len(out["sessions"]), len(dates))
            for row in out["sessions"] + out["trades"] + out["decisions"]:
                if "flags" in row:
                    self.assertEqual(row["flags"], sorted(set(row["flags"])))
            if out["cell"] and "n_sessions" in out["cell"]:
                self.assertEqual(out["cell"]["n_priced"] + out["cell"]["n_unpriced"],
                                 out["cell"]["n_sessions"])

    def test_speed(self):
        dates, data = random_market(60)
        built = data.build()
        for spec_id in SPEC_IDS:
            start = time.time()
            run(built, spec(spec_id, dates))
            self.assertLess(time.time() - start, 8, spec_id)


if __name__ == "__main__":
    unittest.main()
