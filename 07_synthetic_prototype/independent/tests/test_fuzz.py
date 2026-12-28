"""Random gaps, halts, invalid prices and settings: what must hold whatever the
data.  No expected prices here, only rules that every output has to satisfy."""

import copy
import json
import os
import random
import unittest

from independent import run
from independent.config import SPEC_IDS, load_spec
from independent.tests.synth import mins, spec
from independent.tests.test_run import random_market


def spoil(dates, data, rng):
    """A few changes near the minutes that matter, of every kind."""
    hot = ["09:30", "09:34", "09:35", "09:36", "09:37", "09:59", "10:00", "10:01",
           "10:29", "10:31", "12:59", "13:01", "15:29", "15:31", "15:58", "15:59"]
    for d in dates:
        if rng.random() < 0.1:
            data.closes[d] = "13:00"  # later rows stay, as a vendor may send them
        for _ in range(rng.randint(0, 2)):
            time = rng.choice(hot)
            m, length = mins(time), rng.choice([1, 1, 2, 40])
            last = min(m + length - 1, 959)
            end = "%02d:%02d" % (last // 60, last % 60)
            kind = rng.choice(["G-halt", "G-notrade", "G-notrade", "G-data", None, "bad"])
            if kind == "bad":
                data.bars[d][m] = [rng.choice(["NaN", "0", "1", "900"]) if rng.random() < 0.5
                                   else x for x in data.bars[d].get(m, ["400"] * 4 + [1])[:4]] + [5]
                continue
            data.drop(d, time, end, kind)
            if kind == "G-halt":
                start = m * 60 - rng.choice([0, 20, 90])
                stop = (last + 1) * 60 + rng.choice([0, 15])
                clock = lambda s: "%02d:%02d:%02d" % (s // 3600, s % 3600 // 60, s % 60)
                data.halt(d, clock(start), rng.choice([clock(stop), clock(stop), None]))
            if rng.random() < 0.3:
                data.recover(d, time, 400, 401, 399, 400)
    return data


class Fuzz(unittest.TestCase):
    def check(self, out, paper_or_exec):
        json.dumps(out, allow_nan=False)
        for s in out["sessions"]:  # IC-46, and INTERFACE §3.1 for the others
            if "literal_row" not in s:
                self.assertTrue(set().union(*(t["flags"] for t in out["trades"]
                                              if t["date"] == s["date"])) <= set(s["flags"]))
        if not paper_or_exec:
            if out["cell"]:  # IC-88
                self.assertEqual(out["cell"]["class"] == "incomplete",
                                 any(s["literal_row"] == "processed" and s["flags"]
                                     for s in out["sessions"]))
            return
        for d in out["decisions"]:
            if d["action"] == "unresolved":  # IC-58
                self.assertEqual((d["flags"], {d[k] for k in ("p", "sigma", "UB", "LB",
                                                              "vwap")}), ([], {None}))
        cell = out["cell"]
        self.assertEqual(cell["class"] is None, cell["n_sessions"] == 0)  # IC-67
        status = {s["date"]: s["equity_status"] for s in out["sessions"]}
        for o in out["orders"]:
            self.assertEqual(o["equity_status"], status[o["date"]])  # IC-85
        trades = {}
        for t in out["trades"]:
            trades.setdefault(t["date"], []).append(t)
        equity, known = None, True
        for s in out["sessions"]:
            own = trades.get(s["date"], [])
            if s["status"] == "priced":
                self.assertAlmostEqual(s["net"], sum(t["net"] for t in own), places=6)
                self.assertEqual(s["unpriced_context"], [])
                self.assertFalse({"data_quality_unresolved", "execution_unobservable",
                                  "equity_unknown"} & set(s["flags"]))
                self.assertTrue(all(t["exit_bar"] for t in own))
            else:
                self.assertIsNone(s["ret"])
                self.assertTrue(all(t["net"] is None for t in own))
            if s["status"] == "warmup":
                self.assertEqual((s["flags"], own), ([], []))
            if s["status"] == "unpriced":
                self.assertTrue(s["flags"])
                self.assertEqual(bool(s["unpriced_context"]),
                                 s["date"] in out["cell"]["unpriced_own"])
            if out["settings"]["equity_rule"] == "compound":
                self.assertEqual(s["equity_status"] == "known", known)
                if equity is not None and known:
                    self.assertAlmostEqual(s["A"], equity, places=6)
                known = known and s["status"] != "unpriced"
                equity = s["A"] + (s["net"] or 0) if known else None
            for before, after in zip(own, own[1:]):  # one position at a time
                self.assertLessEqual(before["exit_bar"], after["entry_bar"])
        for o in out["orders"]:
            if o["fill_ts"] and o["kind"] == "open" and out["run"]["entry_level"] != "E0":
                self.assertLess(o["order_live_ts"], o["fill_ts"])
                self.assertLess(o["fill_ts"], o["entry_expiry_ts"])

    def test_everything(self):
        rng = random.Random(2099)
        seen = set()
        seeds = int(os.environ.get("FUZZ_SEEDS", "12"))
        for seed in range(seeds):
            dates, data = random_market(22, seed)
            built = spoil(dates, data, rng).build()
            for spec_id in SPEC_IDS:
                block = load_spec(spec_id)
                overrides = {name: rng.choice([e["value"]] + e["defined_alternatives"])
                             for name, e in block["settings"].items()}
                changes = {}
                if block["family"] == "exec":
                    changes = {"entry_level": rng.choice(block["fixed"]["entry_levels"]),
                               "cost": {"scenario": rng.choice(["Gross", "Paper cost", "S1"])}}
                out = run(built, spec(spec_id, dates, overrides=overrides, **changes))
                self.check(out, block["family"] in ("paper", "exec"))
                for row in out["sessions"] + out["trades"] + out["decisions"]:
                    seen.update(row.get("flags", []))
        # The pass is only worth something if it reached the unusual branches.
        wanted = ["no_trade_opening_verified", "pc_carried", "recovered_second_source",
                  "decision_price_carried", "equity_unknown", "entry_expired_no_print",
                  "carried_through_notrade", "band_undefined_market_fact",
                  "literal_input_unresolved"]
        if seeds >= 100:  # rare: also covered one by one in test_a and test_b
            wanted += ["exit_ref_delayed", "execution_unobservable"]
        for flag in wanted:
            self.assertIn(flag, seen)

    def test_every_closing_order_with_its_fill_minute_removed(self):
        """§2.5, closing orders: each class, on the orders a clean run sent."""
        dates, clean = random_market(24, 5)
        checked = 0
        for spec_id, level in (("B1-exec.code", "E1"), ("B1-exec.text", "E0")):
            the_spec = spec(spec_id, dates, entry_level=level)
            closes = [o for o in run(clean.build(), the_spec)["orders"]
                      if o["kind"] == "close"]
            self.assertGreater(len(closes), 5)
            for order in closes:
                d, start = order["date"], mins(order["fill_ts"][:5])
                for name in ("G-halt", "G-notrade", "G-data"):
                    data = copy.deepcopy(clean)
                    data.drop(d, order["fill_ts"][:5], "%02d:%02d" % divmod(start + 2, 60),
                              name)
                    if name == "G-halt":  # resumes 20 s into the third minute after
                        data.halt(d, order["fill_ts"], "%02d:%02d:20" % divmod(start + 3, 60))
                    out = run(data.build(), the_spec)
                    got = next(o for o in out["orders"] if o["kind"] == "close"
                               and (o["date"], o["decision_ts"]) == (d, order["decision_ts"]))
                    exit_bar = None if name == "G-data" else (
                        "%02d:%02d" % divmod(start + 3, 60))
                    trade = next(t for t in reversed(out["trades"])
                                 if (t["date"], t["exit_bar"]) == (d, exit_bar)
                                 and t["exit_type"] in ("signal", None))
                    self.assertEqual(got["gap_class"], name)
                    if name == "G-data":
                        self.assertEqual((got["outcome"], trade["exit_ref"]),
                                         ("data_quality_unresolved", None))
                        continue
                    bar_open = float(clean.bars[d][start + 3][0])
                    self.assertEqual((got["ref_price"], trade["exit_ref"],
                                      trade["exit_class"]),
                                     (bar_open, bar_open, "conditional_bar_scenario"))
                    self.assertIn("exit_after_halt" if name == "G-halt"
                                  else "exit_ref_delayed", trade["flags"])
                    checked += 1
        self.assertGreater(checked, 20)

    def test_an_invalid_close_is_a_data_gap_in_strategy_b(self):
        """IC-07: a bar whose close lies outside its range gives the output that
        the same bar gives when it is missing with class G-data."""
        dates, clean = random_market(20, 9)
        for spec_id, level in (("B1-exec.code", "E1"), ("B1-exec.text", "E0"),
                               ("B2-exec.code", "E1"), ("B1-paper", None)):
            the_spec = spec(spec_id, dates, entry_level=level)
            out = run(clean.build(), the_spec)
            places = {(o["date"], o["fill_ts"][:5]) for o in out["orders"]}
            places |= {(t["date"], t[k]) for t in out["trades"]
                       for k in ("entry_bar", "exit_bar")}
            places |= {(dates[-1], "10:07"), (dates[-1], "15:40"), (dates[3], "11:29")}
            self.assertGreater(len(places), 8)
            for d, time in sorted(places):
                bad, gone = copy.deepcopy(clean), copy.deepcopy(clean)
                bad.bars[d][mins(time)][3] = "900"
                gone.drop(d, time, name="G-data")
                self.assertEqual(run(bad.build(), the_spec), run(gone.build(), the_spec),
                                 (spec_id, d, time))


if __name__ == "__main__":
    unittest.main()
