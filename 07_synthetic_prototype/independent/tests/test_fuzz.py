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


COSTS = {"Gross": ("0", "0", "0", "0"), "S1": ("0.01", "0.01", "0.01", "0.0035")}


def same_bar_case(out, trade, built):
    """Which exit of IC-83 is this trade, whose exit lies in its entry's bar?
    Worked from the output and the data set only.  None: not allowed."""
    if trade["exit_type"] in ("stop", "target"):  # at its own level only
        at_level = trade["exit_ref"] == trade[trade["exit_type"]]
        return "level" if at_level and trade["stop_exit_ref"] != "gap_open" else None
    day, entry = trade["date"], trade["entry_bar"]
    close = dict(map(tuple, built["calendar"]))[day]
    extended = trade["entry_class"] == "next_bar_open_proxy" and (
        out["settings"]["lifetime_rule"] != "F-AX3"
        or out["settings"]["notrade_record"] == "nextbar_fill")
    paper_b = out["spec_id"] in ("B0-paper", "B1-paper", "B2-paper")
    if trade["exit_type"] == "scheduled":
        last = "%02d:%02d" % divmod(mins(close) - 1, 60)
        if entry == last:
            return "7b" if extended else None
        later = [r for r in built["primary"] if r[0] == day and entry < r[1] < close]
        names = {g[1]: g[2] for g in built["gaps"] if g[0] == day}
        minutes = ["%02d:%02d" % divmod(m, 60) for m in range(mins(entry) + 1, mins(close))]
        if (not later and names.get(last) == "G-notrade"
                and all(names.get(m) in ("G-notrade", "G-halt") for m in minutes)
                and "scheduled_exit_carried" in trade["flags"]
                and trade["exit_class"] == "conditional_bar_scenario"):
            return "7a"
        return None
    if trade["exit_type"] == "signal" and paper_b and extended:
        return "7c" if mins(entry) % 30 == 29 else None
    return None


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
    def check_reported(self, out, built):
        """IC-90, recomputed from the rest of the output and the volumes."""
        cell, is_exec = out["cell"], "-exec" in out["spec_id"]
        sessions = {s["date"]: s for s in out["sessions"]}
        volume = {(r[0], r[1]): r[6] for r in built["primary"]}
        second = {(r[0], r[1]): r[6] for r in (built["second"] or {"rows": []})["rows"]}
        for t in out["trades"]:
            if t["entry_bar"] == t["exit_bar"]:
                self.assertIsNotNone(same_bar_case(out, t, built), t)
            risk = None
            if out["spec_id"] in ("A1-exec", "A2-exec") and t["shares"] is not None:
                s_in, _, s_stop, c = map(float, COSTS[out["run"]["cost"]["scenario"]])
                risk = t["shares"] * (t["R_real"] + s_in + s_stop + 2 * c) / (
                    sessions[t["date"]]["A"])
            self.same(t["account_risk"], risk)
            for name in ("entry", "exit"):
                expected = None
                if is_exec and t["shares"] is not None and t[name + "_bar"]:
                    place = (t["date"], t[name + "_bar"])
                    if "recovered_second_source" in sessions[t["date"]]["flags"] and (
                            place in second):
                        continue
                    expected = t["shares"] / volume[place]
                self.same(t[name + "_participation"], expected)
        counts = {}
        for s in out["sessions"]:
            if s["status"] != "warmup":
                for flag in s["flags"]:
                    counts[flag] = counts.get(flag, 0) + 1
        self.assertEqual(cell["flag_sessions"], counts)
        if load_spec(out["spec_id"])["fixed"].get("position_rule") == "B1-paper":
            seen = [d for d in out["decisions"] if d["UB"] is not None]
            self.assertEqual(cell["band_vwap"], {
                "above_band_below_vwap": sum(d["UB"] < d["p"] < d["vwap"] for d in seen),
                "below_band_above_vwap": sum(d["vwap"] < d["p"] < d["LB"] for d in seen)})
        else:
            self.assertIsNone(cell["band_vwap"])
        for key in ("headline", "descriptive", "or_low", "or_high"):
            series = cell[key]
            if series is None or series["mean_ret"] is None:
                continue
            n = series.get("n", cell["n_sessions"])
            self.same(series["mean_ret_252"], series["mean_ret"] * 252)
            compound = out["settings"]["equity_rule"] == "compound"
            level = 1 + series["total_return"]
            self.same(series["ann_return"],  # IC-90: null at zero or less
                      level ** (252 / n) - 1 if compound and level > 0 else None)

    def same(self, got, expected):
        if expected is None:
            self.assertIsNone(got)
        else:
            self.assertAlmostEqual(got, expected, delta=1e-9 * max(1, abs(expected)))

    def check(self, out, paper_or_exec, built):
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
        self.check_reported(out, built)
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
                               "cost": {"scenario": rng.choice(["Gross", "S1"])}}
                out = run(built, spec(spec_id, dates, overrides=overrides, **changes))
                self.check(out, block["family"] in ("paper", "exec"), built)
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

    def test_exits_in_the_entry_bar(self):
        """IC-83: a long gap after, or around, an entry, up to the close.  Each
        exit in the entry's bar is one of the three cases or a level."""
        rng, seen = random.Random(83), {}
        dates, clean = random_market(17, 8)
        files = [("A1-paper.touch", None, ("09:36",)), ("A2-exec", "E1", ("09:36", "09:37")),
                 ("A1-exec", "E2", ("09:37", "09:38")), ("B1-paper", None, ()),
                 ("B0-paper", None, ()), ("B1-exec.code", "E1", ()), ("B1-exec.text", "E0", ())]
        for trial in range(20 * int(os.environ.get("FUZZ_SEEDS", "12"))):
            data = copy.deepcopy(clean)
            spec_id, level, starts = files[trial % len(files)]
            for d in dates[15:]:
                start = mins(rng.choice(starts)) if starts else (
                    600 + 30 * rng.randrange(12) + rng.choice([-1, 0, 1, 2]))
                # To the close, to the last bar, or to a decision bar.
                end = rng.choice([959, 959, 958, 958, 957, min(959, 30 * (start // 30) + 58)])
                name = rng.choice(["G-notrade", "G-notrade", "G-notrade", "G-halt"])
                data.drop(d, "%02d:%02d" % divmod(start, 60), "%02d:%02d" % divmod(end, 60), name)
                if name == "G-halt":
                    data.halt(d, "%02d:%02d:00" % divmod(start, 60),
                              "%02d:%02d:00" % divmod(end + 1, 60))
                    if rng.random() < 0.5 and end == 959:
                        data.gaps[-1][2] = "G-notrade"
                if end < 959 and rng.random() < 0.6:  # the bar after it moves by 3%
                    o = clean.bars[d][end + 1][0]
                    c = "%.2f" % (float(o) * rng.choice([0.97, 1.03]))
                    data.bars[d][end + 1] = [o, max(o, c), min(o, c), c, 700]
                    if spec_id in ("B0-paper", "B1-paper") and rng.random() < 0.7:
                        # The last bar before the gap moves too: an order at once.
                        b = "%.2f" % (float(o) * rng.choice([0.97, 1.03]))
                        data.bars[d][start - 1] = [b, b, b, b, 700]
                if rng.random() < 0.15:  # one unknown minute, or one bar, inside
                    m = rng.randint(start, end)
                    data.gaps = [g for g in data.gaps if g[:2] != [d, "%02d:%02d" % divmod(m, 60)]]
                    if rng.random() < 0.5:
                        data.bars[d][m] = list(clean.bars[d][m])
            built = data.build()
            overrides = {"lifetime_rule": rng.choice(["F-AX3", "SG-reopen", "SG-nextbar"]),
                         "notrade_record": rng.choice(["zero_no_fill", "nextbar_fill",
                                                       "unpriced"])}
            out = run(built, spec(spec_id, dates, first=dates[15], overrides=overrides,
                                  entry_level=level))
            self.check(out, True, built)
            for t in out["trades"]:
                if t["entry_bar"] == t["exit_bar"]:
                    case = same_bar_case(out, t, built)
                    seen.setdefault(case, set()).add(spec_id.split("-")[0][0] + (
                        "-exec" if "exec" in spec_id else "-paper"))
        self.assertEqual(set(seen) - {"level"}, {"7a", "7b", "7c"})
        self.assertEqual(seen["7c"], {"B-paper"})
        self.assertGreaterEqual(seen["7a"], {"A-paper", "A-exec", "B-paper", "B-exec"})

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
