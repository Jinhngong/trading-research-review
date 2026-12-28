"""Strategy B, paper and -exec files.  Expected figures are worked by hand."""

import unittest
from fractions import Fraction

from independent import run
from independent.config import load_spec
from independent.market import Market
from independent.windows import Windows
from independent.tests.synth import Data, mins, run_tested, spec, weekdays

N = 18
DATES = weekdays(N)
T = DATES[14]   # the first session with 14 before it
T2 = DATES[15]  # the first with 15 before it

EXEC = ("B1-exec.text", "B1-exec.code", "B2-exec.text", "B2-exec.code")


def history(dates=DATES, closes=None):
    """Every session opens at 100, trades at 101 and closes its last bar at 100.
    Every move is 0.01, so the bands are 101 and 99 when Oday = PC = 100."""
    data = Data(dates, "101", closes)
    for d in dates:
        last = mins(data.closes[d]) - 1
        data.bar(d, "09:30", 100, 101, 100, 101)
        data.bars[d][last] = ["101", "101", "100", "100", 1000]
    return data


def at(out, date, tau=None):
    if tau is None:
        return next(s for s in out["sessions"] if s["date"] == date)
    return next(d for d in out["decisions"] if (d["date"], d["tau"]) == (date, tau))


def go(data, spec_id, dates=DATES, first=T, last=T, test_inputs=None, **changes):
    return run_tested(data.build(), spec(spec_id, dates, first=first, last=last, **changes),
                      test_inputs)


class Signals(unittest.TestCase):
    def test_warm_up_and_first_band(self):
        out = run(history().build(), spec("B0-paper", DATES))
        self.assertEqual([s["status"] for s in out["sessions"]],
                         ["warmup"] * 14 + ["priced"] * 4)
        self.assertEqual(out["cell"]["n_sessions"], 4)
        first = out["sessions"][0]
        self.assertEqual((first["pc_status"], first["PC_raw"], first["PC"], first["Oday"]),
                         (None, None, None, 100.0))
        self.assertEqual(out["sessions"][1]["pc_status"], "last_bar")
        d = at(out, T, "10:00")
        self.assertEqual((d["sigma"], d["UB"], d["LB"], d["p"], d["action"], d["vwap"]),
                         (0.01, 101.0, 99.0, 101.0, "none", None))  # on the band: none
        self.assertEqual(d["window_dates"], DATES[13::-1])
        self.assertEqual(d["passed_over"], [])
        out = run(history().build(), spec("B2-paper", DATES))
        self.assertEqual([s["status"] for s in out["sessions"]].count("warmup"), 15)

    def test_b0_reverses_and_never_goes_flat(self):
        data = history().flat(T, "10:29", "10:29", "102").flat(T, "11:59", "11:59", "98")
        out = go(data, "B0-paper")
        self.assertEqual([d["action"] for d in out["decisions"]][:5],
                         ["none", "open_long", "none", "none", "reverse_to_short"])
        first, second = out["trades"]
        self.assertEqual((first["shares"], first["entry_bar"], first["entry_price"],
                          first["exit_bar"], first["exit_price"], first["exit_type"]),
                         (1000, "10:29", 102.001, "11:59", 97.999, "signal"))
        self.assertAlmostEqual(first["result_per_share"], 97.999 - 102.001 - 0.007)
        self.assertEqual((second["side"], second["exit_type"], second["exit_ref"],
                          second["exit_class"]),
                         (-1, "scheduled", 100.0, "idealised:same_print_as_decision"))
        self.assertAlmostEqual(out["sessions"][0]["net"],
                               1000 * (-4.002 - 0.007 + 97.999 - 100.001 - 0.007))

    def test_paper_stop_and_stateless_rule_differ(self):
        # At 11:00 the price is on the upper band with VWAP below it.
        # (Bar 09:31 at 99.5 keeps VWAP under 101 despite the 102 print.)
        data = history().flat(T, "10:29", "10:29", "102").flat(T, "09:31", "09:31", "99.5")
        paper, code = go(data, "B1-paper"), go(data, "B1-exec.code")
        self.assertLess(at(paper, T, "11:00")["vwap"], 101.0)
        self.assertEqual([d["action"] for d in paper["decisions"]][:4],
                         ["none", "open_long", "none", "none"])  # strict stop: held
        self.assertEqual([d["action"] for d in code["decisions"]][:4],
                         ["none", "open_long", "close", "none"])  # signal 0: closed

    def test_no_reentry_at_the_same_decision(self):  # F-B4
        # Price above the band and below VWAP: closed, re-opened, closed ...
        data = history().flat(T, "09:31", "09:58", "110").flat(T, "09:59", "15:58", "102")
        out = go(data, "B1-paper")
        self.assertEqual([d["action"] for d in out["decisions"]][:4],
                         ["open_long", "close", "open_long", "close"])
        out = go(data, "B1-exec.code")
        self.assertEqual({d["action"] for d in out["decisions"]}, {"none"})

    def test_dividend_step(self):
        data = history()
        data.dividends.append({"ex_date": T, "amount": "0.5"})
        text, code = go(data, "B1-exec.text"), go(data, "B1-exec.code")
        self.assertEqual((at(text, T)["PC"], at(code, T)["PC"], at(code, T)["PC_raw"]),
                         (100.0, 99.5, 100.0))
        self.assertEqual(at(code, T, "10:00")["LB"], 99.5 * 0.99)
        data.dividends[0]["amount"] = None
        text, code = go(data, "B1-exec.text"), go(data, "B1-exec.code")
        self.assertEqual(at(text, T)["status"], "priced")
        self.assertEqual((at(code, T)["status"], at(code, T)["unpriced_context"],
                          at(code, T)["PC"]), ("unpriced", ["previous_close"], None))

    def test_early_close_decisions(self):  # F-B7
        data = history(closes={T: "13:00"})
        out = go(data, "B0-paper")
        self.assertEqual([d["tau"] for d in out["decisions"]][-1], "12:30")


class PreviousClose(unittest.TestCase):
    """SPEC §4.8, cases 1 to 7."""
    S = DATES[13]

    def case(self, data, **overrides):
        out = go(data, "B0-paper", overrides=overrides)
        s = at(out, T)
        return s["pc_status"], s["PC_raw"], s["status"], s["flags"], s["unpriced_context"]

    def test_case_1(self):
        self.assertEqual(self.case(history()), ("last_bar", 100.0, "priced", [], []))

    def test_case_2_and_strict(self):
        data = history().drop(self.S, "15:57", "15:59", "G-notrade")
        data.bar(self.S, "15:56", 101, 101, "100.5", "100.5")
        self.assertEqual(self.case(data), ("carried", 100.5, "priced", ["pc_carried"], []))
        self.assertEqual(self.case(data, pc_rule="strict"),
                         ("undefined", None, "priced", ["no_trade_pc_undefined"], []))

    UNKNOWN = ("undefined", None, "unpriced", ["data_quality_unresolved"], ["previous_close"])

    def test_case_3(self):
        for name in ("G-data", None):
            self.assertEqual(self.case(history().drop(self.S, "15:59", name=name)),
                             self.UNKNOWN)
        data = history().drop(self.S, "15:59", name="G-notrade").drop(self.S, "15:58")
        self.assertEqual(self.case(data), self.UNKNOWN)

    def test_case_4(self):
        for close in ("NaN", "0", "105"):  # not a number, not above zero, out of range
            self.assertEqual(self.case(history().bar(self.S, "15:59", 100, 101, 99, close)),
                             self.UNKNOWN)

    def test_case_5(self):
        data = history().drop(self.S, "09:30", "12:00", "G-halt")
        data.drop(self.S, "12:01", "15:59", "G-notrade").halt(self.S, "09:00:00", "12:01:00")
        # The band is formed from an older session, which T lacks: use T2.
        out = go(data, "B0-paper", first=T2, last=T2)
        self.assertEqual(at(out, T2)["pc_status"], "last_bar")
        out = go(data, "B0-paper", first=T, last=T)
        self.assertEqual(at(out, T)["status"], "warmup")
        self.assertEqual((at(out, T)["pc_status"], at(out, T)["flags"]), ("undefined", []))
        # The same with a verified absence one session later.
        s = DATES[15]
        data = history().drop(s, "09:30", "15:59", "G-notrade")
        out = go(data, "B0-paper", first=DATES[16], last=DATES[16])
        got = at(out, DATES[16])
        self.assertEqual((got["pc_status"], got["status"], got["ret"], got["flags"]),
                         ("undefined", "priced", 0.0, ["no_trade_pc_undefined"]))
        self.assertEqual(out["decisions"], [])
        # One minute without evidence makes it a data gap.
        data.gaps.remove([s, "12:00", "G-notrade"])
        out = go(data, "B0-paper", first=DATES[16], last=DATES[16])
        self.assertEqual(at(out, DATES[16])["unpriced_context"], ["previous_close"])

    def test_case_6(self):
        data = history(closes={self.S: "13:00"})
        data.flat(self.S, "13:00", "13:05", "55")  # delivered after the close
        data.bar(self.S, "12:59", 101, 101, "100.25", "100.25")
        got = go(data, "B0-paper", first=T2, last=T2, dates=DATES)
        self.assertEqual(at(got, T2)["pc_status"], "last_bar")
        s = at(go(data, "B0-paper"), T)
        self.assertEqual((s["pc_status"], s["PC_raw"]), ("last_bar", 100.25))

    def test_case_7(self):
        got = ("recovered", 100.75, "priced", ["recovered_second_source"], [])
        for data in (history().drop(self.S, "15:59"),
                     history().drop(self.S, "15:59", name="G-notrade"),  # contradicted
                     history().bar(self.S, "15:59", 100, 101, 99, "105")):
            data.recover(self.S, "15:59", 101, 101, 100, "100.75")
            self.assertEqual(self.case(data), got)
        data = history().drop(self.S, "15:59")
        data.recover(self.S, "15:59", 101, 101, 100, "100.75", adjusted=True)
        self.assertEqual(self.case(data), self.UNKNOWN)
        data = history().drop(self.S, "15:59", name="G-halt").halt(
            self.S, "15:59:00", None).recover(self.S, "15:59", 101, 101, 100, "100.75")
        self.assertEqual(self.case(data)[0], "carried")  # the halt record governs


class BandWindow(unittest.TestCase):
    """SPEC §4.5."""

    def windows(self, data, rule):
        fixed = load_spec("B2-paper")["fixed"]
        return Windows(Market(data.build(), "B"), DATES[0], "carry_verified", rule,
                       fixed["window"], fixed["vol_returns"], fixed["vol_divisor"])

    def both(self, data, index, time="09:59"):
        return [self.windows(data, rule).band(index, mins(time))
                for rule in ("W-substitute", "W-strict")]

    def test_complete_and_insufficient(self):
        a, b = self.both(history(), 14)
        self.assertEqual((a.status, b.status, a.sigma, b.sigma),
                         ("complete", "complete", Fraction(1, 100), Fraction(1, 100)))
        self.assertEqual([x.status for x in self.both(history(), 13)],
                         ["insufficient_history"] * 2)

    def test_market_fact(self):
        data = history().drop(DATES[10], "09:59", name="G-notrade")
        data.bar(DATES[0], "09:59", 104, 104, 104, 104)  # the older session: move 0.04
        a, b = self.both(data, 15)
        self.assertEqual((a.status, b.status), ("substituted", "undefined_market_fact"))
        self.assertEqual(a.dates, [DATES[i] for i in range(14, -1, -1) if i != 10])
        self.assertEqual(a.passed_over, [[DATES[10], "absent_notrade"]])
        self.assertEqual(a.sigma, Fraction(13 + 4, 1400))
        self.assertEqual([x.status for x in self.both(data, 14)],
                         ["insufficient_history", "undefined_market_fact"])

    def test_absence_is_tested_before_the_other_bar(self):
        # Bar m is a data gap; bar 09:30 is verified absent: a market fact.
        data = history().drop(DATES[10], "09:59", name="G-data")
        data.drop(DATES[10], "09:30", name="G-notrade")
        a, b = self.both(data, 15)
        self.assertEqual((a.status, b.status), ("substituted", "undefined_market_fact"))

    def test_unknown(self):
        for change in (lambda d: d.drop(DATES[5], "09:59"),
                       lambda d: d.drop(DATES[5], "09:30", name="G-data"),
                       lambda d: d.bar(DATES[5], "09:59", 101, 101, 101, 102),
                       lambda d: d.bar(DATES[5], "09:30", 99, 101, 100, 101)):
            data = history()
            change(data)
            self.assertEqual([x.status for x in self.both(data, 16)], ["unresolved"] * 2)
            # Older than the fourteenth slot: never reached.
            self.assertEqual([x.status for x in self.windows_at(data, 5 + 15)],
                             ["complete"] * 2)

    def windows_at(self, data, index):
        dates = weekdays(index + 1)
        longer = history(dates)
        for d in DATES:
            longer.bars[d] = data.bars[d]
        longer.gaps = data.gaps
        return self.both(longer, index)

    def test_strict_market_fact_decides_over_unknown(self):
        data = history().drop(DATES[10], "09:59", name="G-notrade").drop(DATES[5], "09:59")
        a, b = self.both(data, 16)
        self.assertEqual((a.status, b.status), ("unresolved", "undefined_market_fact"))

    def test_early_close(self):
        a, b = self.both(history(closes={DATES[10]: "13:00"}), 15, "13:29")
        self.assertEqual((a.status, a.passed_over, b.status),
                         ("substituted", [[DATES[10], "absent_calendar"]],
                          "undefined_market_fact"))

    def test_unresolved_band_leaves_the_session_unpriced(self):
        data = history().drop(DATES[5], "11:59").flat(T, "10:29", "10:29", "102")
        out = go(data, "B0-paper")
        s = at(out, T)
        self.assertEqual((s["status"], s["flags"], s["unpriced_context"]),
                         ("unpriced", ["data_quality_unresolved"], ["band_window"]))
        last = out["decisions"][-1]
        self.assertEqual((last["tau"], last["action"], last["p"], last["window_dates"],
                          last["band_window_status"], last["position_before"]),
                         ("12:00", "unresolved", None, None, "unresolved", 1))
        self.assertEqual((out["trades"][0]["exit_bar"], out["trades"][0]["net"]),
                         (None, None))

    def test_exit_and_hold(self):  # F-B11
        data = history(closes={DATES[10]: "13:00"}).flat(T, "12:59", "12:59", "102")
        data.flat(T, "13:00", "15:58", "101.5")
        out = go(data, "B0-paper", overrides={"window_rule": "W-strict"})
        first, after = at(out, T, "13:30"), at(out, T, "14:00")
        self.assertEqual((first["action"], first["flags"], first["UB"], first["p"]),
                         ("close", ["band_undefined_market_fact", "closed_band_undefined"],
                          None, 101.5))
        self.assertEqual((after["action"], after["flags"]),
                         ("none", ["band_undefined_market_fact"]))
        self.assertEqual((out["trades"][0]["exit_type"], out["trades"][0]["flags"]),
                         ("signal", ["closed_band_undefined"]))
        self.assertEqual(at(out, T)["status"], "priced")
        out = go(data, "B0-paper", overrides={"window_rule": "W-strict",
                                              "strict_undefined_action": "hold"})
        self.assertEqual((at(out, T, "13:30")["action"], at(out, T, "13:30")["flags"]),
                         ("none", ["band_undefined_market_fact", "held_band_undefined"]))
        self.assertEqual(out["trades"][0]["exit_type"], "scheduled")


class Volatility(unittest.TestCase):
    """SPEC §4.9."""
    last = DATES[17]

    def data(self):
        """Closes 100, 101, 100, ...: fourteen returns of +1% and −1/101."""
        data = history()
        for i, d in enumerate(DATES):
            c = "101" if i % 2 else "100"
            data.bar(d, "15:59", 101, 101, 100, c)
        return data.flat(self.last, "10:29", "15:58", "104")

    def go(self, data, spec_id="B2-paper", **changes):
        return go(data, spec_id, first=self.last, last=self.last, **changes)

    def test_size(self):
        out = self.go(self.data())
        s = at(out, self.last)
        up, down = 0.01, -1 / 101
        mean = (up + down) / 2
        sd = (sum((r - mean) ** 2 for r in [up, down] * 7) / 13) ** 0.5
        self.assertAlmostEqual(s["sigma_d"], sd, places=15)
        self.assertEqual((s["vol_window_status"], s["vol_dates"]),
                         ("complete", DATES[16:1:-1]))
        self.assertEqual(out["trades"][0]["shares"], int(100000 * 0.02 / sd / 100))

    def test_cap_by_side_and_zero_volatility(self):
        flat = history().flat(self.last, "10:29", "15:58", "104")
        self.assertEqual(self.go(flat)["trades"][0]["shares"], 4000)  # σd = 0: the cap
        margin = {"scenario": "M-maint-ref"}
        out = self.go(flat, "B2-exec.text", margin=margin)
        self.assertEqual(out["trades"][0]["shares"], 4000)
        flat = history().flat(self.last, "10:29", "15:58", "98")
        out = self.go(flat, "B2-exec.text", margin=margin)
        self.assertEqual((out["trades"][0]["side"], out["trades"][0]["shares"]), (-1, 3330))
        out = self.go(flat, "B1-exec.text", margin=margin)
        self.assertEqual(out["trades"][0]["shares"], 1000)  # IC-31

    def test_unknown_close(self):
        s = DATES[5]
        data = self.data().drop(s, "15:59")
        out = self.go(data)
        got = at(out, self.last)
        self.assertEqual((got["vol_window_status"], got["status"], got["flags"],
                          got["unpriced_context"]),
                         ("unresolved", "unpriced", ["data_quality_unresolved"], ["vol_window"]))
        trade = out["trades"][0]
        self.assertEqual((trade["shares"], trade["net"], trade["exit_type"]),
                         (None, None, "scheduled"))
        self.assertIsNotNone(trade["result_per_share"])
        # Without a position it is a zero, and the status stays on the row.
        out = self.go(history().drop(s, "15:59"))
        got = at(out, self.last)
        self.assertEqual((got["vol_window_status"], got["status"], got["ret"], got["flags"]),
                         ("unresolved", "priced", 0.0, []))

    def test_market_fact_close(self):
        s = DATES[5]
        data = self.data().drop(s, "09:30", "15:59", "G-notrade")
        data.drop(self.last, "09:30", name="G-data")  # changes nothing
        out = self.go(data)
        got = at(out, self.last)
        self.assertEqual((got["vol_window_status"], got["status"], got["ret"], got["flags"]),
                         ("undefined_market_fact", "priced", 0.0, ["no_trade_vol_undefined"]))
        self.assertEqual(out["decisions"], [])
        # B1 does not read σd and follows its own rule.
        out = self.go(data, "B1-paper")
        self.assertEqual(at(out, self.last)["unpriced_context"], ["opening_input"])
        # A carried close is a value; under strict it is a market fact.
        data = self.data().drop(s, "15:59", name="G-notrade")
        self.assertEqual(at(self.go(data), self.last)["vol_window_status"], "complete")
        out = self.go(data, overrides={"pc_rule": "strict"})
        self.assertEqual(at(out, self.last)["flags"], ["no_trade_vol_undefined"])


class InsideTheSession(unittest.TestCase):
    """SPEC §2.6 and §2.5 for Strategy B."""

    def test_before_the_first_decision(self):  # IC-14
        data = history().drop(T, "09:30", name="G-notrade").drop(DATES[13], "15:59")
        s = at(go(data, "B1-paper"), T)
        self.assertEqual((s["status"], s["flags"]), ("priced", ["no_trade_opening_verified"]))
        s = at(go(data, "B1-paper", overrides={"opening_gap_record": "unpriced_any"}), T)
        self.assertEqual((s["flags"], s["unpriced_context"], s["Oday"]),
                         (["data_quality_unresolved"], ["opening_input", "previous_close"],
                          None))
        data = history().bar(T, "09:30", 99, 101, 100, 101)  # the open is out of range
        self.assertEqual(at(go(data, "B1-paper"), T)["unpriced_context"], ["opening_input"])

    def test_carried_decision_price(self):
        data = history().flat(T, "10:27", "10:27", "102").drop(
            T, "10:28", "10:29", "G-notrade")
        out = go(data, "B1-exec.text")
        d = at(out, T, "10:30")
        self.assertEqual((d["p"], d["flags"], d["action"]),
                         (102.0, ["decision_price_carried"], "open_long"))
        self.assertEqual(out["trades"][0]["entry_bar"], "10:31")
        # In a paper file the decision bar is the fill reference as well.
        out = go(data, "B1-paper")
        self.assertEqual(at(out, T, "10:30")["flags"],
                         ["decision_price_carried", "entry_expired_no_print"])
        self.assertEqual((out["trades"], at(out, T)["status"]), ([], "priced"))
        out = go(data, "B1-paper", overrides={"lifetime_rule": "SG-nextbar"})
        trade = out["trades"][0]
        self.assertEqual((trade["entry_bar"], trade["entry_ref"], trade["entry_class"]),
                         ("10:30", 101.0, "next_bar_open_proxy"))

    def test_paper_decision_bar_in_a_halt(self):  # IC-20
        data = history().flat(T, "10:27", "10:27", "102").drop(
            T, "10:28", "10:29", "G-halt").halt(T, "10:28:00", "10:30:00")
        out = go(data, "B1-paper")
        self.assertEqual(at(out, T, "10:30")["flags"],
                         ["decision_price_carried", "no_order_halt"])
        self.assertEqual(at(out, T, "10:30")["action"], "open_long")

    def test_unknown_inputs(self):
        def context(data, spec_id):
            out = go(data, spec_id)
            return at(out, T)["unpriced_context"]
        gap = history().drop(T, "10:10", name="G-data")
        self.assertEqual(context(gap, "B1-paper"), ["vwap_input"])
        self.assertEqual(context(gap, "B0-paper"), [])
        self.assertEqual(at(go(gap, "B0-paper"), T)["status"], "priced")
        gap = history().drop(T, "10:29", name="G-data")
        self.assertEqual(context(gap, "B1-exec.code"), ["decision_bar"])
        gap.drop(T, "10:28").drop(DATES[3], "10:29")
        self.assertEqual(context(gap, "B1-exec.code"),
                         ["band_window", "decision_bar", "vwap_input"])
        self.assertEqual(context(history().bar(T, "10:29", 101, 101, 101, 102), "B0-paper"),
                         ["decision_bar"])  # IC-07: a close out of its range
        after = history().drop(T, "15:40", name="G-data")
        self.assertEqual(context(after, "B1-paper"), [])

    def test_vwap_is_exact_without_a_verified_minute(self):
        data = Data(DATES, "100")
        data.bar(T, "09:31", 101, 104, 101, 102, v=3000)
        data.drop(T, "09:32", "09:59", "G-notrade")
        d = at(go(data, "B1-paper"), T, "10:00")
        # (100·1000 + (104 + 101 + 102)/3·3000) / 4000
        self.assertAlmostEqual(d["vwap"], (100 * 1000 + 307 * 1000) / 4000, places=12)
        self.assertEqual(d["p"], 102.0)

    def test_exit_timing_and_costs(self):
        data = history().flat(T, "10:29", "10:58", "102")
        data.bar(T, "10:31", 103, 103, 102, 102).bar(T, "11:01", 105, 105, 101, 101)
        out = go(data, "B1-exec.code", cost={"scenario": "Paper cost"})
        trade = out["trades"][0]
        self.assertEqual((trade["entry_bar"], trade["entry_price"], trade["exit_bar"],
                          trade["exit_price"], trade["exit_type"]),
                         ("10:31", 103.001, "11:01", 104.999, "signal"))
        out = go(data, "B1-exec.code", entry_level="E0")
        self.assertEqual((out["trades"][0]["entry_bar"], out["trades"][0]["entry_class"]),
                         ("10:30", "idealised:zero_latency_next_print"))
        self.assertEqual(out["orders"][0]["order_live_ts"], "10:30:00")

    def test_reversal_with_a_missing_fill_bar(self):
        data = history().flat(T, "10:29", "11:28", "102").flat(T, "11:29", "15:58", "98")
        reversal = lambda out: [(o["kind"], o["side"], o["outcome"], o["fill_ts"],
                                 o["fill_class"]) for o in out["orders"][1:]]
        out = go(data, "B1-exec.text")
        self.assertEqual(at(out, T, "11:30")["action"], "reverse_to_short")
        proxy = "next_bar_open_proxy"
        self.assertEqual(reversal(out), [("close", 1, "filled", "11:31:00", proxy),
                                         ("open", -1, "filled", "11:31:00", proxy)])
        data.drop(T, "11:31", "11:32", "G-notrade")
        out = go(data, "B1-exec.text")
        self.assertEqual(reversal(out)[:2], [
            ("close", 1, "filled", "11:33:00", "conditional_bar_scenario"),
            ("open", -1, "expired", None, None)])
        self.assertEqual(out["trades"][0]["flags"], ["exit_ref_delayed"])
        self.assertEqual(at(out, T, "12:00")["action"], "open_short")  # IC-25

    def test_working_order(self):  # IC-26
        data = history().flat(T, "10:29", "10:58", "102").drop(
            T, "11:01", "11:45", "G-notrade")
        out = go(data, "B1-exec.code")
        self.assertEqual(at(out, T, "11:00")["action"], "close")
        d = at(out, T, "11:30")
        self.assertEqual((d["action"], d["position_before"], d["flags"]),
                         ("working", 1, ["decision_price_carried"]))
        self.assertEqual(at(out, T, "12:00")["position_before"], 0)
        self.assertEqual(out["trades"][0]["exit_bar"], "11:46")

    def test_working_opening_order(self):
        data = history().flat(T, "10:29", "15:58", "102").drop(
            T, "10:31", "11:10", "G-notrade")
        nextbar = {"lifetime_rule": "SG-nextbar"}
        out = go(data, "B1-exec.code", overrides=nextbar)
        d = at(out, T, "11:00")
        self.assertEqual((d["action"], d["position_before"]), ("working", 0))
        self.assertEqual(at(out, T, "11:30")["position_before"], 1)
        self.assertEqual((out["trades"][0]["entry_bar"], out["orders"][0]["entry_expiry_ts"]),
                         ("11:11", "11:12:00"))
        # No later bar: the order lives to the close and nothing else is sent.
        data.drop(T, "11:11", "15:59", "G-notrade")
        out = go(data, "B1-exec.code", overrides=nextbar)
        self.assertEqual({d["action"] for d in out["decisions"][2:]}, {"working"})
        self.assertEqual((len(out["orders"]), at(out, T)["status"]), (1, "priced"))

    def test_known_halt_blocks_the_opening_half_only(self):
        data = history().flat(T, "10:29", "11:28", "102").flat(T, "11:29", "15:58", "98")
        data.halt(T, "11:29:50", "11:30:30")  # over before the 11:31 fill bar
        out = go(data, "B1-exec.text")
        self.assertEqual((at(out, T, "11:30")["action"], at(out, T, "11:30")["flags"]),
                         ("reverse_to_short", ["no_order_halt"]))
        self.assertEqual([o["kind"] for o in out["orders"]], ["open", "close", "open"])
        self.assertEqual(at(out, T, "12:00")["position_before"], 0)

    def test_halt_rows(self):
        data = history().flat(T, "10:29", "10:58", "102").drop(T, "11:01", "11:04", "G-halt")
        data.halt(T, "11:00:30", "11:05:00")
        out = go(data, "B1-exec.code")
        self.assertEqual((out["trades"][0]["exit_bar"], out["trades"][0]["flags"],
                          out["trades"][0]["exit_class"]),
                         ("11:05", ["exit_after_halt"], "conditional_bar_scenario"))
        data = history().flat(T, "10:29", "15:58", "102").drop(T, "10:31", "10:34", "G-halt")
        data.halt(T, "10:30:30", "10:35:00")
        out = go(data, "B1-exec.code")
        s = at(out, T)
        self.assertEqual((s["status"], s["flags"], s["unpriced_context"]),
                         ("unpriced", ["execution_unobservable"], ["fill_reference"]))
        self.assertEqual(at(out, T, "10:30")["flags"], ["execution_unobservable"])

    def test_scheduled_exit(self):
        base = lambda: history().flat(T, "10:29", "15:57", "102")
        out = go(base().drop(T, "15:58", "15:59", "G-notrade"), "B1-exec.text")
        self.assertEqual((out["trades"][0]["exit_bar"], out["trades"][0]["flags"]),
                         ("15:57", ["scheduled_exit_carried"]))
        out = go(base().drop(T, "15:58", name="G-data").drop(T, "15:59", name="G-notrade"),
                 "B1-exec.text")  # IC-28
        self.assertEqual((at(out, T)["flags"], at(out, T)["unpriced_context"]),
                         (["data_quality_unresolved"], ["scheduled_exit"]))

    def test_zero_size_and_unknown_equity(self):
        data = history().flat(T, "10:29", "10:29", "102")
        out = go(data, "B1-exec.text", test_inputs={"A_0": "99"})
        self.assertEqual((at(out, T)["flags"], out["orders"], at(out, T)["ret"]),
                         (["no_order_zero_size"], [], 0.0))
        data.drop(T, "10:31").flat(DATES[16], "10:29", "10:29", "102")
        out = go(data, "B1-exec.text", last=DATES[16])
        self.assertEqual([s["status"] for s in out["sessions"]],
                         ["unpriced", "priced", "unpriced"])
        self.assertEqual(out["sessions"][1]["equity_status"], "unknown")   # rule 3
        self.assertIn("equity_unknown", out["sessions"][2]["flags"])       # rule 4
        self.assertEqual(out["sessions"][2]["unpriced_context"], [])


class NoLookAhead(unittest.TestCase):
    """Nothing that is later than a decision may change it."""

    def test_later_bars_change_no_earlier_decision(self):
        import copy
        import random
        rng = random.Random(7)
        data = history()
        for d in DATES:
            level = 10000
            for m in range(571, 960):
                level += rng.randint(-8, 8)
                lo, hi = level - rng.randint(0, 5), level + rng.randint(0, 5)
                data.bars[d][m] = ["%d.%02d" % divmod(x, 100) for x in (level, hi, lo, level)] + [
                    rng.randint(1, 5000)]
        changed = copy.deepcopy(data)
        cut = mins("12:00")
        for m in range(cut, 960):  # everything from 12:00 of the last session on
            changed.bars[DATES[16]][m] = ["130"] * 4 + [9]
        for spec_id in EXEC + ("B0-paper", "B1-paper", "B2-paper"):
            a, b = (go(x, spec_id, first=T2, last=DATES[16]) for x in (data, changed))
            early = lambda out: [d for d in out["decisions"]
                                 if d["date"] != DATES[16] or d["tau"] <= "12:00"]
            self.assertEqual(early(a), early(b))
            self.assertGreater(len(early(a)), 12)
            self.assertEqual(a["sessions"][0], b["sessions"][0])


if __name__ == "__main__":
    unittest.main()
