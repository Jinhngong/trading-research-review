"""The four code files (SPEC §4.10).  Expected figures are recomputed in the
test from the listing lines quoted there, or worked by hand."""

import math
import unittest

from independent.codefiles import round_shares
from independent.tests.synth import Data, mins, run_tested, spec, weekdays

FILES = ("B1-code-py", "B1-code-matlab", "B2-code-py", "B2-code-matlab")
DATES = weekdays(22)


def market(dates=DATES):
    """Opens at 100, trades at 101 with a wobble that differs by day, closes at
    a level that differs by day."""
    data = Data(dates, "101")
    for i, d in enumerate(dates):
        data.bar(d, "09:30", 100, 101, 100, 101)
        data.bar(d, "15:59", 101, 101, 100, "100.%02d" % (17 * i % 90))
    return data


def signal_day(data, date, price="104", start="10:29", end="15:58"):
    return data.flat(date, start, end, price)


def go(data, spec_id, dates=DATES, test_inputs=None, **changes):
    return run_tested(data.build(), spec(spec_id, dates, **changes), test_inputs)


def by_date(out):
    return {s["date"]: s for s in out["sessions"]}


class Table(unittest.TestCase):
    def test_first_seventeen_days(self):
        for spec_id in FILES:
            rows = go(market(), spec_id)["sessions"]
            self.assertEqual([r["literal_row"] for r in rows],
                             ["not_in_loop"] + ["skipped"] * 13 + ["processed"] * 8)
            self.assertEqual((rows[0]["literal_input_status"], rows[1]["literal_input_status"],
                              rows[1]["ret"], rows[1]["aum"]),
                             (None, "resolved", None, 100000.0))
            self.assertEqual([r["literal_aum_source"] for r in rows[13:16]],
                             [None, "unwritten", "written"])
            self.assertEqual({tuple(r["labels"]) for r in rows}, {()})

    def test_volatility_windows(self):
        data = market()
        signal_day(data, DATES[16])
        closes = [float(data.bars[d][mins("15:59")][3]) for d in DATES]
        rets = [None] + [closes[i] / closes[i - 1] - 1 for i in range(1, len(DATES))]

        def std(values):
            mean = math.fsum(values) / len(values)
            return math.sqrt(math.fsum((x - mean) ** 2 for x in values) / (len(values) - 1))
        # Day 17 is index 16: Python returns of days 2 to 15, MATLAB 2 to 16.
        for spec_id, sd in (("B2-code-py", std(rets[1:15])), ("B2-code-matlab", std(rets[1:16]))):
            out = go(data, spec_id)
            rows = out["sessions"]
            self.assertEqual([r["spy_dvol"] for r in rows[:16]], [None] * 16)
            self.assertAlmostEqual(rows[16]["spy_dvol"], sd, places=15)
            self.assertEqual(rows[16]["shares"], round(1000 * min(4, 0.02 / sd)))
        for spec_id, shares in (("B2-code-py", 4000), ("B1-code-py", 1000)):
            self.assertEqual(go(market(), spec_id)["sessions"][15]["shares"], shares)

    def test_signal_to_result(self):
        data = signal_day(market(), DATES[15], "104", "10:29", "11:57")
        data.flat(DATES[15], "11:58", "12:28", "99.75").flat(DATES[15], "12:29", "15:58", "97")
        out = go(data, "B1-code-py", last=DATES[15])
        row, trades = out["sessions"][15], out["trades"]
        self.assertEqual([(t["side"], t["entry_bar"], t["exit_bar"], t["exit_type"])
                          for t in trades],
                         [(1, "10:29", "11:59", "signal"), (-1, "12:29", "15:59", "scheduled")])
        last = float(data.bars[DATES[15]][mins("15:59")][3])
        self.assertEqual((row["shares"], row["orders"]), (1000, 4))
        self.assertAlmostEqual(row["gross"], 1000 * ((99.75 - 104) - (last - 97)), places=6)
        self.assertAlmostEqual(row["commission"], 4 * 3.5)
        self.assertAlmostEqual(row["net"], sum(t["net"] for t in trades), places=6)
        self.assertAlmostEqual(row["aum"], 100000 + row["net"], places=6)
        taus = [d["tau"] for d in out["decisions"] if d["date"] == DATES[15]]
        self.assertEqual((taus[0], taus[-1], len(taus)), ("10:00", "15:30", 12))
        self.assertEqual(out["decisions"][0]["signal"], 0)
        self.assertNotIn("action", out["decisions"][0])

    def test_reversal_is_two_orders_and_the_minimum_applies(self):
        data = signal_day(market(), DATES[15], "104", "10:29", "11:28")
        signal_day(data, DATES[15], "96", "11:29", "15:58")
        out = go(data, "B1-code-py", last=DATES[15], test_inputs={"A_0": "5000"})
        row = out["sessions"][15]
        self.assertEqual((row["shares"], row["orders"]), (50, 4))
        self.assertAlmostEqual(row["commission"], 4 * 0.35)

    def test_rounding(self):
        self.assertEqual([round_shares(2.5, False), round_shares(2.5, True),
                          round_shares(3.5, False), round_shares(-2.5, True)], [2, 3, 4, -3])

    def test_dividend(self):
        data = market()
        data.dividends.append({"ex_date": DATES[15], "amount": "0.5"})
        row = by_date(go(data, "B1-code-py"))[DATES[15]]
        prev = float(data.bars[DATES[14]][mins("15:59")][3])
        self.assertEqual(row["prev_close_adjusted"], prev - 0.5)
        data.dividends[0]["amount"] = None  # zero in the listing, and unresolved
        out = go(data, "B1-code-py")
        row = by_date(out)[DATES[15]]
        self.assertEqual((row["prev_close_adjusted"], row["literal_input_status"],
                          row["flags"]), (prev, "unresolved", ["literal_input_unresolved"]))
        self.assertEqual(out["cell"], {"withheld": "F-B12", "class": "incomplete"})


class SkippedAndAbsent(unittest.TestCase):
    def test_skip_tests_differ(self):
        # §4.10: 09:30 absent on one of the first 14 days.  On day 15 MATLAB has
        # no value in the first row and skips; Python processes.
        data = market().drop(DATES[4], "09:30", name="G-notrade")
        py, ml = (go(data, s)["sessions"][14] for s in ("B1-code-py", "B1-code-matlab"))
        self.assertEqual((py["literal_row"], ml["literal_row"]), ("processed", "skipped"))
        self.assertEqual((py["literal_input_status"], ml["literal_input_status"]),
                         ("resolved", "resolved"))

    def test_restart_after_a_skip(self):
        # Day 18 starts at 09:31, a minute with fewer than 14 earlier rows.
        data = signal_day(market(), DATES[15])
        for d in DATES[:14]:  # 09:31 absent on 14 days
            data.drop(d, "09:31", name="G-notrade")
        data.drop(DATES[17], "09:30", name="G-notrade")
        out = go(data, "B1-code-matlab")
        rows = out["sessions"]
        self.assertEqual([r["literal_row"] for r in rows[14:19]],
                         ["processed"] * 3 + ["skipped", "processed"])
        self.assertNotEqual(rows[16]["aum"], 100000.0)
        self.assertEqual((rows[17]["ret"], rows[17]["aum"]), (None, 100000.0))
        self.assertEqual((rows[18]["aum_read"], rows[18]["literal_aum_source"],
                          rows[18]["labels"]),
                         (100000.0, "unwritten",
                          ["literal, equity restarted after a skipped row"]))
        self.assertEqual(rows[19]["labels"], rows[18]["labels"])

    def test_absent_day(self):
        data = signal_day(market(), DATES[16]).drop(DATES[17], "09:30", "15:59", "G-data")
        out = go(data, "B1-code-py")
        rows = out["sessions"]
        self.assertEqual((rows[17]["literal_row"], rows[17]["literal_input_status"],
                          rows[17]["aum"], rows[17]["flags"]),
                         ("absent", "unresolved", None, []))  # IC-42
        self.assertEqual((rows[18]["aum_read"], rows[18]["prev_close_adjusted"]),
                         (rows[16]["aum"], float(data.bars[DATES[16]][mins("15:59")][3])))
        self.assertEqual(rows[18]["labels"], ["literal, inputs unresolved"])
        self.assertEqual(rows[19]["labels"], ["literal, equity from an unresolved session",
                                              "literal, inputs unresolved"])
        # A day without any print, on verified evidence, resolves everything.
        data = signal_day(market(), DATES[16]).drop(DATES[17], "09:30", "15:59", "G-notrade")
        out = go(data, "B2-code-py")
        self.assertEqual({r["literal_input_status"] for r in out["sessions"][1:]}, {"resolved"})
        self.assertEqual(out["cell"]["class"], None)

    def test_volatility_closes_in_the_audit(self):
        # An unknown close at day 3 (index 2) is not a decision input of B1.
        data = market().drop(DATES[2], "15:59", name="G-data")
        b1 = go(data, "B1-code-py")["sessions"]
        self.assertEqual([i for i, r in enumerate(b1)
                          if r["literal_input_status"] == "unresolved"], [2, 3])
        # B2-py reads closes d-16 to d-2, MATLAB d-16 to d-1, from d = 15 on.
        b2 = go(data, "B2-code-py")["sessions"]
        self.assertEqual([i for i, r in enumerate(b2)
                          if r["literal_input_status"] == "unresolved"], [2, 3, 15, 16, 17, 18])

    def test_missing_minutes_and_the_lag(self):
        data = signal_day(market(), DATES[15]).drop(DATES[15], "10:29", name="G-notrade")
        out = go(data, "B1-code-py", last=DATES[15])
        self.assertEqual(out["trades"][0]["entry_bar"], "10:59")  # no 10:30 decision
        self.assertEqual(out["sessions"][15]["literal_input_status"], "resolved")
        # A gap at a non-decision minute of an earlier day is no input today,
        # and one at a decision minute is, for as long as the window reaches it.
        data = market().drop(DATES[3], "10:15")
        self.assertEqual([i for i, r in enumerate(go(data, "B1-code-py")["sessions"])
                          if r["literal_input_status"] == "unresolved"], [3])
        data = market().drop(DATES[3], "10:29")
        self.assertEqual([i for i, r in enumerate(go(data, "B1-code-py")["sessions"])
                          if r["literal_input_status"] == "unresolved"],
                         [3] + list(range(4, 18)))

    def test_missing_close_takes_the_cap(self):
        # A close that is not a number in a kept row: 4x while a window holds it.
        data = market().bar(DATES[5], "15:59", 101, 101, 100, "NaN")
        out = go(data, "B2-code-py")
        rows = out["sessions"]
        self.assertEqual([r["shares"] for r in rows[16:22]][:1], [4000])
        self.assertIsNone(rows[16]["spy_dvol"])
        self.assertEqual(rows[16]["literal_input_status"], "unresolved")

    def test_bars_after_an_early_close_are_kept(self):
        data = market()
        data.closes[DATES[15]] = "13:00"
        signal_day(data, DATES[15])
        out = go(data, "B1-code-py", last=DATES[15])
        self.assertEqual(out["trades"][0]["exit_bar"], "15:59")
        self.assertEqual(out["sessions"][15]["literal_input_status"], "resolved")

    def test_recovered_bar_is_a_row(self):  # IC-09
        data = signal_day(market(), DATES[15]).drop(DATES[15], "10:29")
        data.recover(DATES[15], "10:29", 104, 104, 104, 104)
        out = go(data, "B1-code-py", last=DATES[15])
        self.assertEqual(out["trades"][0]["entry_bar"], "10:29")
        self.assertEqual(out["sessions"][15]["flags"], [])


if __name__ == "__main__":
    unittest.main()
