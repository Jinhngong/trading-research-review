#!/usr/bin/env python3
"""Do the tests catch a planted fault? Prototype, provisional configuration.

    python3 tests/mutants.py WORKDIR [causality|fixtures|frozen] [NAME ...]

Each mutant is a copy of the engine, or of the independent program where its last item says
so, with one deliberate error, written under WORKDIR.
The first list breaks causality or the handling of gaps: the causality tests must fail
on every one. The second list breaks a rule: the fixtures must fail on every one. The
causality run stops at its first failed check, so the checks named are the first that
noticed and not all; a fault that is missed has had the whole run. The third puts a value of
the frozen file into the code, or lets a file through that contradicts itself:
tests/frozen_values.py must fail on every one. The programs themselves are not touched.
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
    # the exception of VAL 3, assertion 7, made wider than its three cases
    ("fill_beyond_the_stop_leaves_at_the_stop", "strategy_a.py",
     "        through_stop(cfg, tab, led, s, d, t, minute)\n",
     '        leave(cfg, t, minute, p.S, p.S - p.d * cfg.s_stop, "resting_order_level", "stop",\n'
     '              "resting_level")\n'),
    ("target_that_the_bar_never_reached", "strategy_a.py",
     '"through by one tick": reach >= tick}[test]',
     '"through by one tick": reach >= -50 * tick and m == start}[test]'),
    ("adverse_scenario_without_the_fill_bar", "strategy_a.py",
     "adv = min(fill_bar.l, f.price) if side == 1 else max(fill_bar.h, f.price)",
     "adv = f.price"),
    ("through_stop_leaves_in_the_fill_bar", "strategy_a.py",
     'f = closing_order(tab, d, b + 1, "conditional_bar_scenario")',
     'f = closing_order(tab, d, b, "conditional_bar_scenario")'),
    ("carried_exit_ignores_a_later_bar", "strategy_a.py",
     'm = tab.latest_bar(d, last) if k == "G-notrade" else None',
     'm = tab.latest_bar(d, last) and int(t["entry_bar"][:2]) * 60 + int(t["entry_bar"][3:]) '
     'if k == "G-notrade" else None'),
    ("carried_exit_over_an_unverified_minute", "table.py",
     "            if self.gap_class(d, x) not in VERIFIED:\n                return None\n"
     "            x -= 1", "            x -= 1"),
    ("carried_exit_under_a_halt_at_the_close", "strategy_a.py",
     '        if k == "G-halt":\n            s.fail("execution_unobservable", "scheduled_exit")\n'
     '            return\n        m = tab.latest_bar(d, last) if k == "G-notrade" else None',
     '        m = tab.latest_bar(d, last) if k in VERIFIED else None'),
    ("stop_in_the_entry_bar_at_its_open", "strategy_a.py", "ref = b.o if beyond else S",
     "ref = b.o if beyond or m == start else S"),
    ("fill_beyond_the_stop_leaves_at_the_close_of_its_bar", "strategy_a.py",
     "    if not f.filled:\n        s.fail(f.flag, f.context)\n        return\n    s.see(tab.bar(d, f.minute))",
     "    if not f.filled:\n        scheduled_exit(cfg, tab, s, d, t, tab.last(d), 'scheduled_close', True)\n"
     "        return\n    s.see(tab.bar(d, f.minute))"),
    ("stop_passed_over_when_nothing_follows", "strategy_a.py", "        if stop_hit:\n",
     "        if stop_hit and (m > start or tab.latest_bar(d, last) != m):\n"),
    ("later_stop_never_gaps", "strategy_a.py", "ref = b.o if beyond else S", "ref = S"),
    ("signal_exit_priced_in_an_earlier_bar", "strategy_b.py",
     'ref = tau - 1 if day.paper else tau if cfg.level == "E0" else tau + 1',
     'ref = tau - 1 if day.paper or cfg.level == "E0" and day.pos == 1 else tau if cfg.level == "E0" else tau + 1'),
    ("ledger_row_without_the_gap_context", "strategy_b.py",
     'with day.led.where("vwap_input"):', "with day.led.where(None):"),
    ("previous_close_names_the_wrong_bar", "strategy_b.py",
     "[before[0], m2t(pc.bar),", "[before[0], m2t(tab.last(before[0]) - 1),"),
]
# IC-63 and IC-80: what an unusable second source may not do, and what a volume is.
UNUSABLE = 'if not s or s["adjusted"] or not s["convention_proof"]:\n            return out'
ROWS_TESTED = UNUSABLE.replace(
    "return out", 'for r in s["rows"] if s else ():\n                parse(*r[2:], True)\n'
                  "            return out")
MUTANTS += [
    ("unusable_source_rows_are_tested", "table.py", UNUSABLE, ROWS_TESTED),
    ("adjusted_source_is_used", "table.py", UNUSABLE,
     UNUSABLE.replace(' or s["adjusted"]', "")),
    ("unproven_source_is_used", "table.py", UNUSABLE,
     UNUSABLE.replace(' or not s["convention_proof"]', "")),
    ("true_is_a_volume", "table.py", "if type(v) is not int or v <= 0:",
     "if not isinstance(v, int) or v <= 0:"),
    ("a_decimal_volume_from_the_cache", "table.py", "typed=True", "typed=False"),
    # next to the cases 7a to 7c: what comes before a scheduled exit
    ("later_stop_passed_over_for_a_carried_exit", "strategy_a.py", "        if stop_hit:\n",
     "        if stop_hit and (m == start or tab.latest_bar(d, last) != m):\n"),
    ("target_passed_over_when_nothing_follows", "strategy_a.py",
     "        if target_hit:\n            ref = b.o",
     "        if target_hit and tab.latest_bar(d, last) != m:\n            ref = b.o"),
    ("a_fill_at_the_stop_is_inside_it", "strategy_a.py", 'if t["_R_real"] <= 0:',
     'if t["_R_real"] < 0:'),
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
     't["target"] = price + Fraction(cfg.fixed["target_R"]) * p.d * t["_R_real"]',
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
    ("invalid_second_source_bar_is_used", "table.py",
     "not (good and inside and self.open_ok(b)):                       # IC-92",
     "not self._usable(good, inside, m):"),
    ("invalid_second_source_bar_is_no_evidence", "table.py",
     '                self._gap[d, m] = "G-data"\n        for (d, m), s', '        for (d, m), s'),
    ("stop_passed_over_in_the_last_bar_of_the_day", "strategy_a.py", "        if stop_hit:\n",
     "        if stop_hit and (m > start or tab.latest_bar(d, last) != m):\n"),
    ("any_fraction_is_a_number", "common.py", "(\\.[0-9]+)?", "([./][0-9]+)?"),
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
    ("any_grid_level_accepted", "config.py",
     "        if not (                                        # IC-86",
     "        if False and not (                              # IC-86"),
    # version 0.6: test inputs and reported figures
    ("target_accepted_as_an_override", "config.py",
     '        if s is None or v not in [s["value"]] + s["defined_alternatives"]:',
     '        if k == "target_R" and s:\n            c.target_R = v\n            continue\n'
     '        if s is None or v not in [s["value"]] + s["defined_alternatives"]:'),
    ("json_number_accepted_as_a_test_input", "config.py",
     "def _number(v, least, strict):\n    x = dec(v) if isinstance(v, str) else None",
     "def _number(v, least, strict):\n    x = dec(str(v))"),
    ("m_paper_accepted_in_an_exec_file", "config.py",
     'isinstance(m["scenario"], str) and m["scenario"] in c.caps:\n        lo, sh = c.caps[m["scenario"]]',
     'isinstance(m["scenario"], str) and m["scenario"] in dict(c.caps, **{"M-paper": 0}):\n'
     '        lo, sh = c.caps.get(m["scenario"], ("4", "4"))'),
    ("test_input_beside_the_field_it_replaces", "config.py",
     'ex and run.get("cost") is None and isinstance(v, dict)', "ex and isinstance(v, dict)"),
    ("account_risk_without_the_entry_cost", "session.py",
     "r + cfg.s_in + cfg.s_stop + 2 * cfg.c", "r + cfg.s_stop + 2 * cfg.c"),
    ("participation_from_the_entry_bar_only", "runner.py",
     'Fraction(t["shares"], tab.bar(d, t2m(t[leg + "_bar"])).v))',
     'Fraction(t["shares"], tab.bar(d, t2m(t["entry_bar"])).v))'),
    ("band_vwap_counts_a_tie", "strategy_b.py", "s.band_vwap[0] += UB < p < vwap",
     "s.band_vwap[0] += UB < p <= vwap"),
    ("flags_counted_once_a_cell", "cell.py", "collections.Counter(\n               f for x in live for f in x[4])",
     "collections.Counter(\n               {f for x in live for f in x[4]})"),
    ("annualised_over_365_days", "cell.py", "curve ** (252 / len(r)) - 1",
     "curve ** (365 / len(r)) - 1"),
    ("annualised_return_in_a_fixed_reference_run", "cell.py", "None if fre or curve <= 0 else",
     "None if curve <= 0 else"),
]
# VAL B-10 tells the fixtures to avoid a share count at an exact half, so no fixture can
# tell the two roundings apart. It is listed so that the gap stays visible.
WORKERS = "3"
# IC-94: a program that trades something else than its frozen file says.
FROZEN = [
    ("target_multiple_in_the_code", "strategy_a.py", 'Fraction(cfg.fixed["target_R"]) * p.d',
     "10 * p.d"),
    ("risk_fraction_in_the_code", "strategy_a.py", 'Fraction(cfg.fixed["risk_fraction"])',
     "Fraction(1, 100)"),
    ("r_budget_with_its_own_percent", "session.py", 'Fraction(cfg.fixed["risk_fraction"])',
     "Fraction(1, 100)"),
    ("settings_not_checked", "config.py", "<= set(SETTINGS[k])", "<= {v['value'], *v['defined_alternatives']}"),
    ("missing_keys_not_checked", "config.py", "        if set(x) != set(keys.split()):",
     "        if set(x) - set(keys.split()):"),
    ("window_not_checked", "config.py", '"window": (14,)', '"window": (14, 9)'),
    ("rounding_not_checked", "config.py", "        if k not in read and v not in allowed.get(k, ()):",
     '        if k not in read and k != "rounding" and v not in allowed.get(k, ()):'),
    ("entry_levels_not_checked", "config.py", '        "vol_target"}\n',
     '        "vol_target", "entry_levels"}\n'),
]
# IC-94: one label, one state; the keys inside an entry; what `fixed` follows.
FROZEN += [
    ("a_label_may_have_two_states", "config.py", "if place.setdefault(name, part) != part:",
     "if False:"),
    ("not_built_is_not_read", "config.py", '"defined_alternatives", "not_built"):',
     '"defined_alternatives"):'),
    ("labels_compared_with_their_tail", "config.py", 'label.split(",")[0].strip()',
     "label.strip()"),
    ("white_space_makes_another_name", "config.py", 'label.split(",")[0].strip()',
     'label.split(",")[0]'),
    ("capitals_make_another_name", "config.py", ".strip().casefold()", ".strip()"),
    ("what_is_empty_counts_as_null", "config.py", 'fields = spec["manifest_fields"]\n    if not',
     'fields = spec["manifest_fields"] or {}\n    if fields and not'),
    ("states_of_a_setting_not_checked", "config.py",
     '        one_state("%s: %s" % (sid, k), v, INSIDE["settings"])\n', ""),
    ("states_of_margin_and_cost_not_checked", "config.py",
     '        one_state("%s: %s" % (sid, k), v, INSIDE[k])\n', ""),
    ("inner_keys_not_checked", "config.py", ' or set(entry) - {"note"} != keys:', ":"),
    ("fixed_need_not_follow_its_setting", "config.py", 'if spec["fixed"][key] != x:',
     "if False:"),
    ("a_run_may_ask_for_an_unbuilt_label", "config.py",
     'v not in [s["value"]] + s["defined_alternatives"]:',
     'v not in [s["value"]] + s["defined_alternatives"] + s["not_built"]:'),
]
# Fixtures S-20 and S-21 alone must notice these.
RULES += [
    ("rows_of_an_unusable_source_tested", "table.py", UNUSABLE, ROWS_TESTED),
    ("an_unusable_source_contradicts_a_class", "table.py", UNUSABLE,
     "if not s:\n            return out"),
    ("a_level_in_a_later_bar_passed_over", "strategy_a.py", "        if stop_hit:\n",
     "        if stop_hit and (m == start or tab.latest_bar(d, last) != m):\n"),
]
# The same faults in the other program: its agreement with the engine must rest on both.
MUTANTS += [
    ("second_program_tests_unusable_rows", "market.py",
     'second["convention_proof"] is True):\n            return',
     'second["convention_proof"] is True):\n            _load_rows(second["rows"] if second '
     "else ())\n            return", "independent"),
    ("second_program_reads_an_unproven_source", "market.py",
     'and second["convention_proof"] is True):', "and True):", "independent"),
    ("second_program_takes_true_as_a_volume", "market.py", "if type(volume) is not int or",
     "if not isinstance(volume, int) or", "independent"),
    ("second_program_passes_over_a_stop_in_the_entry_bar", "strategy_a.py",
     "        if stopped:\n", "        if stopped and m > trade.entry_minute:\n", "independent"),
]
FROZEN += [
    ("second_program_lets_a_label_have_two_states", "frozen.py", "    if twice:\n",
     "    if False:\n", "independent"),
    ("second_program_does_not_read_not_built", "frozen.py",
     '(in_use, entry["defined_alternatives"], not_built)]',
     '(in_use, entry["defined_alternatives"], ())]', "independent"),
    ("second_program_compares_labels_with_their_tail", "frozen.py",
     'label.split(",", 1)[0].strip().casefold()', "label.strip().casefold()", "independent"),
    ("second_program_keeps_white_space", "frozen.py", ".strip().casefold()", ".casefold()",
     "independent"),
    ("second_program_takes_what_is_empty_for_null", "frozen.py", "if fields is not None:",
     "if fields:", "independent"),
    ("second_program_takes_a_level_not_built", "frozen.py", 'entry_levels=[["E0", "E1", "E2"]]',
     'entry_levels=[["E0", "E1", "E2"], ["E0", "E1", "E2", "EQ"]]', "independent"),
]
KNOWN_GAP = {"python_rounds_half_up": "not testable: B-10 avoids the exact half"}


def one(m, work, kind="causality"):
    name, fn, old, new = m[:4]
    d = os.path.join(work, name)
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, (m[4:] or ("engine",))[0]), os.path.join(d, "mutant"),
                    ignore=shutil.ignore_patterns("__pycache__", "tests"))
    p = os.path.join(d, "mutant", fn)
    with open(p, encoding="utf-8") as f:
        s = f.read()
    if s.count(old) != 1:
        return name, "NOT PLANTED: text found %d times" % s.count(old), []
    with open(p, "w", encoding="utf-8") as f:
        f.write(s.replace(old, new))
    env = dict(os.environ, SPECS_DIR=os.path.join(ROOT, "specs"))
    cmd = {"fixtures": [os.path.join(ROOT, "tools", "run_fixtures.py")],
           "frozen": [os.path.join(HERE, "frozen_values.py"), "--until-fail"],
           "causality": [os.path.join(HERE, "causality.py"), "--scale", "0.2",
                         "--until-fail"]}[kind]
    r = subprocess.run([sys.executable] + cmd + ["--impl", "mutant", "--path", d,
                        "--workers", WORKERS, "--show", "0"],
                       capture_output=True, text=True, env=env)
    hit = (re.findall(r"^(.*?)\s+\d+ checks\s+FAIL", r.stdout, re.M) if kind == "causality"
           else re.findall(r"^  FAIL\s+\d+\s+(.*)$", r.stdout, re.M))
    crash = re.findall(r"^(\S+)\s+ERROR", r.stdout, re.M) if kind == "causality" else []
    if r.returncode and not hit and crash:              # stopped with an error: no check failed
        return name, "CRASHED", crash
    return name, "caught" if r.returncode and hit else "MISSED", hit


def main():
    work, which = (sys.argv[1:] + [None])[:2]
    names = sys.argv[3:]
    jobs = [(m, kind) for kind, some in (("causality", MUTANTS), ("fixtures", RULES),
                                         ("frozen", FROZEN))
            for m in some if which in (None, kind)]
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
