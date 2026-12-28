#!/usr/bin/env python3
"""Do the tests catch a planted fault? Prototype, provisional configuration.

    python3 tests/mutants.py WORKDIR [causality|fixtures] [NAME ...]

Each mutant is a copy of the engine with one deliberate error, written under WORKDIR.
The first list breaks causality or the handling of gaps: the causality tests must fail
on every one. The second list breaks a rule: the fixtures must fail on every one. The
engine itself is not touched.
"""
import concurrent.futures as cf
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MUTANTS = [
    ("vwap_reads_next_bar", "strategy_b.py", "for m in range(OPEN, tau):",
     "for m in range(OPEN, tau + 1):"),
    ("decision_reads_next_close", "strategy_b.py",
     "p, carried = decision_price(day, tau)", "p, carried = decision_price(day, tau + 1)"),
    ("band_window_includes_today", "strategy_b.py",
     "day.bands = {tau: band_window(tab, d, tau - 1, before, w_rule)",
     "day.bands = {tau: band_window(tab, d, tau - 1, [d] + before, w_rule)"),
    ("volatility_includes_today", "strategy_b.py", "vol = vol_window(tab, before, pc_rule)",
     "vol = vol_window(tab, [d] + before, pc_rule)"),
    ("size_from_fill_price", "strategy_a.py",
     "p.P_ref = bars[M0935].o if paper else last.c",
     "p.P_ref = tab.bar(d, M0935 + (0 if paper else 1)).o if tab.bar(d, M0935 + 1) else last.c"),
    ("e1_checks_the_0935_close", "strategy_a.py", 'if cfg.level == "E2" and p.d * (bars[M0935].c - p.S) <= 0:',
     'if tab.bar(d, M0935) and p.d * (tab.bar(d, M0935).c - p.S) <= 0:'),
    ("data_gap_is_carried", "strategy_a.py", "            if k not in VERIFIED:\n                s.fail(\"data_quality_unresolved\", \"open_position\")\n                return\n", ""),
    ("unclassed_gap_is_no_trade", "table.py", "        return k\n\n    def halt_over",
     "        return k or \"G-notrade\"\n\n    def halt_over"),
    ("window_skips_unknown", "windows.py", "stopped = stopped or len(used) < N", "pass"),
    ("equity_carried_after_a_gap", "equity.py", "self.known, self.A = False, None", "pass"),
    ("lifetime_ignores_the_rule", "orders.py", 'extend = rule == "SG-reopen"', "extend = True"),
    ("sixty_second_delay_accepted", "config.py", "0 < sum(parts) < 60", "0 < sum(parts) <= 63"),
    ("future_halt_known", "table.py", "if a + feed <= decision_ts and a <= decision_ts and (",
     "if ("),
    ("future_restriction_known", "table.py", "if ts(r[\"time\"]) + feed <= decision_ts:", "if True:"),
    ("previous_close_from_older_session", "windows.py",
     "            return unknown                              # case 3, or case 5 without proof",
     "            pass"),
    ("stop_exit_without_a_delay", "strategy_a.py", "exit_live_ts=b * 60 + cfg.lambda_stop",
     "exit_live_ts=b * 60"),
    ("order_priced_at_the_bar_high", "orders.py",
     'return Fill("filled", ref, b.o, ordinary_class, rule=rule, expiry=end)',
     'return Fill("filled", ref, b.h, ordinary_class, rule=rule, expiry=end)'),
    ("known_halt_ignored", "table.py", "            if a + feed <= decision_ts and a <= decision_ts and (",
     "            if False and ("),
    ("known_restriction_ignored", "table.py",
     'if ts(r["time"]) + feed <= decision_ts:', "if False:"),
    ("carried_exit_not_flagged", "strategy_a.py", '"scheduled_exit_carried"',
     '"scheduled_exit_approx"'),
    ("gaps_not_logged", "table.py", "if m not in self._bars.get(d, {})]",
     "if m not in self._bars.get(d, {}) and self.gap_class(d, m)]"),
]
RULES = [
    ("stop_needs_a_trade_through", "strategy_a.py", "stop_hit = side * (near - S) <= 0",
     "stop_hit = side * (near - S) < 0"),
    ("target_wins_a_tie", "strategy_a.py", "        if stop_hit:\n",
     "        if stop_hit and not target_hit:\n"),
    ("stop_never_gaps", "strategy_a.py", "ref = b.o if beyond else S", "ref = S"),
    ("target_pays_costs", "strategy_a.py", 'leave(cfg, t, m, ref, ref, resting, "target")',
     'leave(cfg, t, m, ref, ref - side * cfg.s_out, resting, "target")'),
    ("long_cap_used_for_shorts", "strategy_a.py", "cfg.cap[p.d] / p.P_ref",
     "cfg.cap[1] / p.P_ref"),
    ("target_from_planned_risk", "strategy_a.py",
     't["target"] = price + 10 * p.d * t["_R_real"]',
     't["target"] = price + 10 * p.d * p.R_plan'),
    ("one_commission_a_side_missing", "strategy_a.py",
     '    t["rps"] = t["side"] * (price - t["entry_price"]) - 2 * cfg.c',
     '    t["rps"] = t["side"] * (price - t["entry_price"]) - cfg.c'),
    ("vwap_stop_not_strict", "strategy_b.py", "pos == 1 and p < max(UB, vwap)",
     "pos == 1 and p <= max(UB, vwap)"),
    ("band_test_not_strict", "strategy_b.py", "        if p > UB and closed != 1:",
     "        if p >= UB and closed != 1:"),
    ("re_entry_at_the_same_decision", "strategy_b.py", "        if p > UB and closed != 1:",
     "        if p > UB:"),
    ("divisor_14", "windows.py", "for x in r) / (N - 1)", "for x in r) / N"),
    ("dividend_ignored", "strategy_b.py", "day.PC = raw - Fraction(tab.dividends[d])",
     "day.PC = raw"),
    ("close_after_an_early_close", "strategy_b.py",
     "for tau in range(FIRST_TAU, tab.close[d], 30):\n            if not decide",
     "for tau in range(FIRST_TAU, 960, 30):\n            if tau < tab.close[d] + 1 and not decide"),
    ("python_rounds_half_up", "codefiles.py", "        return round(x) ",
     "        return math.floor(x + 0.5) "),
    ("no_minimum_commission", "codefiles.py",
     'fee = max(float(cfg.fixed["min_commission_per_order"]),',
     "fee = max(0.0,"),
    ("matlab_reads_the_python_window", "codefiles.py",
     "return range(k - 15, k) if k > 14 else None", "return range(k - 15, k - 1) if k > 14 else None"),
    ("skipped_row_carries_equity", "codefiles.py", "prev = aum[k - 1]",
     "prev = next((aum[j] for j in range(k - 1, 0, -1) if kind[j] == 'processed'), A_0)"),
    ("notebook_target_by_touch", "notebooks.py",
     'touch = cfg.fixed["target_test"] == "touch"', "touch = True"),
    ("incomplete_cell_gets_a_headline", "cell.py", "    if not unpriced:\n", "    if True:\n"),
    # found by the read-only audit to pass the 118 listed fixtures
    ("a_stop_pays_the_market_exit_cost", "strategy_a.py",
     "leave(cfg, t, m, ref, ref - side * cfg.s_stop, resting, \"stop\"",
     "leave(cfg, t, m, ref, ref - side * cfg.s_out, resting, \"stop\""),
    ("a_through_stop_pays_the_market_exit_cost", "strategy_a.py",
     "leave(cfg, t, f.minute, f.price, f.price - side * cfg.s_stop,",
     "leave(cfg, t, f.minute, f.price, f.price - side * cfg.s_out,"),
    ("a_scheduled_exit_pays_the_entry_cost", "strategy_a.py",
     "b.c - side * cfg.s_out, fc, \"scheduled\"", "b.c - side * cfg.s_in, fc, \"scheduled\""),
    ("b_exit_pays_the_entry_cost", "strategy_b.py", "exit_price=f.price - side * cfg.s_out",
     "exit_price=f.price - side * cfg.s_in"),
    ("nextbar_rule_used_on_a_halt", "orders.py", 'extend = rule == "SG-reopen"',
     'extend = rule in ("SG-reopen", "SG-nextbar")'),
    ("reopen_rule_used_on_a_no_trade_minute", "orders.py",
     'extend = rule == "SG-nextbar" or record == "nextbar_fill"',
     'extend = rule in ("SG-nextbar", "SG-reopen") or record == "nextbar_fill"'),
    ("recovery_inside_a_halt", "table.py",
     "            if self.halt_over(d, m) is not None:        # IC-64: the record governs\n",
     "            if False:\n"),
    ("invalid_close_accepted", "table.py",
     'return good and (self.strategy == "A" or inside or m == OPEN)', "return good"),
    ("halt_still_on_at_the_resumption", "table.py", "b is None or decision_ts < b):",
     "b is None or decision_ts <= b):"),
    ("halt_known_only_after_its_notice", "table.py",
     "if a + feed <= decision_ts and a <= decision_ts", "if a + feed < decision_ts and a <= decision_ts"),
    ("drawdown_in_absolute_terms", "cell.py", "(peak - curve) / peak", "(peak - curve)"),
    ("skipped_days_count_in_the_class", "codefiles.py",
     "            rec[\"flags\"] = [\"literal_input_unresolved\"]\n",
     "            rec[\"flags\"] = [\"literal_input_unresolved\"]\n            incomplete = True\n"),
    ("order_row_always_says_known", "orders.py", '"equity_status": status,',
     '"equity_status": "known",'),
    ("any_grid_level_accepted", "config.py", 'if name == "Grid" and not (', "if False and not ("),
]
# VAL B-10 tells the fixtures to avoid a share count at an exact half, so no fixture can
# tell the two roundings apart. It is listed so that the gap stays visible.
KNOWN_GAP = {"python_rounds_half_up": "not testable: B-10 avoids the exact half"}


def one(m, work, rule=False):
    name, fn, old, new = m
    d = os.path.join(work, name)
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, "engine"), os.path.join(d, "mutant"),
                    ignore=shutil.ignore_patterns("__pycache__"))
    p = os.path.join(d, "mutant", fn)
    with open(p, encoding="utf-8") as f:
        s = f.read()
    if s.count(old) != 1:
        return name, "NOT PLANTED: text found %d times" % s.count(old), []
    with open(p, "w", encoding="utf-8") as f:
        f.write(s.replace(old, new))
    env = dict(os.environ, SPECS_DIR=os.path.join(ROOT, "specs"))
    cmd = ([os.path.join(ROOT, "tools", "run_fixtures.py")] if rule else
           [os.path.join(HERE, "causality.py"), "--scale", "0.2"])
    r = subprocess.run([sys.executable] + cmd + ["--impl", "mutant", "--path", d,
                        "--workers", "2", "--show", "0"],
                       capture_output=True, text=True, env=env)
    hit = (re.findall(r"^  FAIL\s+\d+\s+(.*)$", r.stdout, re.M) if rule else
           re.findall(r"^(.*?)\s+(?:\d+ checks\s+FAIL|ERROR)", r.stdout, re.M))
    return name, "caught" if r.returncode and hit else "MISSED", hit


def main():
    work, which = (sys.argv[1:] + [None])[:2]
    names = sys.argv[3:]
    jobs = [(m, False) for m in MUTANTS if which != "fixtures"] + [
        (m, True) for m in RULES if which != "causality"]
    jobs = [j for j in jobs if not names or j[0][0] in names]
    with cf.ThreadPoolExecutor(4) as ex:
        res = list(ex.map(lambda j: one(j[0], work, j[1]), jobs))
    for name, state, hit in res:
        print("%-36s %-8s %s" % (name, state, "; ".join(hit)[:150]))
        if state == "MISSED" and name in KNOWN_GAP:
            print("%36s %s" % ("", KNOWN_GAP[name]))
    missed = [r for r in res if r[1] != "caught" and r[0] not in KNOWN_GAP]
    print("%d planted faults, %d caught, %d known gap, %d missed" % (
        len(res), sum(r[1] == "caught" for r in res),
        sum(r[1] != "caught" and r[0] in KNOWN_GAP for r in res), len(missed)))
    sys.exit(1 if missed else 0)


if __name__ == "__main__":
    main()
