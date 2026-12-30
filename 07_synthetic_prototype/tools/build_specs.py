#!/usr/bin/env python3
"""Build the nineteen specification files of gate S1.

Prototype, provisional configuration.

Each specification file holds one configuration block (JSON), the reading of the
shared rules that applies to that file, and the SHA-256 of every rule module it
uses. The rule modules are verbatim extracts of the register, revision 10.1.1, cut by
heading. The hash of a specification file therefore covers its settings and every
word of its rules.

    python3 tools/build_specs.py            write specs/ and specs/MANIFEST.json
    python3 tools/build_specs.py --check    rebuild in memory and compare
"""
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
REGISTER = os.path.join(
    os.path.dirname(ROOT), "06_final_reconciliation", "supporting",
    "FINAL_STRATEGY_SPEC_REGISTER.md")
PROTOCOL = os.path.join(os.path.dirname(REGISTER),
                        "FINAL_VALIDATION_PROTOCOL.md")
SPECS = os.path.join(ROOT, "specs")
VERSION = "0.6.1"
REVISION = "10.1.1"                     # of the register and the protocol
LABEL = "prototype, provisional configuration"

PD = "PROVISIONAL DEFAULT"
DA = "DEFINED ALTERNATIVE — UNREGISTERED"
NB = "NOT BUILT"
ST = "SETTLED"

# module id -> (file name, heading that starts it, heading prefix that ends it)
MODULES = [
    ("R-0.0", "R-0.0_conventions.md", "## 0. Conventions", "### 0.2 "),
    ("R-0.3", "R-0.3_account_equity.md", "### 0.3 ", "---"),
    ("R-1.1", "R-1.1_A_paper.md", "### 1.1 ", "### 1.2 "),
    ("R-1.2", "R-1.2_A2_paper.md", "### 1.2 ", "### 1.3 "),
    ("R-1.3", "R-1.3_A_notebooks.md", "### 1.3 ", "### 1.4 "),
    ("R-1.5", "R-1.5_two_R_units.md", "### 1.5 ", "---"),
    ("R-2.1", "R-2.1_A_event_sequence.md", "### 2.1 ", "### 2.2 "),
    ("R-2.2", "R-2.2_A_entry_levels.md", "### 2.2 ", "### 2.3 "),
    ("R-2.3", "R-2.3_A_sizing_and_orders.md", "### 2.3 ", "### 2.4 "),
    ("R-2.4", "R-2.4_A2_exec.md", "### 2.4 ", "### 2.5 "),
    ("R-2.5", "R-2.5_missing_fill_reference.md", "### 2.5 ", "### 2.6 "),
    ("R-2.6", "R-2.6_missing_bar_in_session.md", "### 2.6 ", "### 2.7 "),
    ("R-2.7", "R-2.7_missing_opening_bar.md", "### 2.7 ", "---"),
    ("R-3", "R-3_margin_scenarios.md", "## 3. Margin", "---"),
    ("R-4.1", "R-4.1_B_definitions.md", "### 4.1 ", "### 4.2 "),
    ("R-4.2", "R-4.2_B_position_rules.md", "### 4.2 ", "### 4.3 "),
    ("R-4.3", "R-4.3_B_sizing.md", "### 4.3 ", "### 4.4 "),
    ("R-4.4", "R-4.4_B_paper_against_code.md", "### 4.4 ", "### 4.5 "),
    ("R-4.5", "R-4.5_B_band_window.md", "### 4.5 ", "### 4.6 "),
    ("R-4.6", "R-4.6_B_executable.md", "### 4.6 ", "### 4.7 "),
    ("R-4.8", "R-4.8_B_previous_close.md", "### 4.8 ", "### 4.9 "),
    ("R-4.9", "R-4.9_B_volatility_window.md", "### 4.9 ", "### 4.10 "),
    ("R-4.10", "R-4.10_B_code_files.md", "### 4.10 ", "---"),
    ("R-5.1", "R-5.1_cost_parameters.md", "### 5.1 ", "### 5.2 "),
    ("R-5.2", "R-5.2_cost_CM-bar.md", "### 5.2 ", "### 5.3 "),
    ("R-5.4", "R-5.4_cost_scenarios.md", "### 5.4 ", "---"),
]
# the two parts of the validation protocol that say how a result is counted
MODULES_VAL = [
    ("V-8.1", "V-8.1_estimators.md", "**Definitions used in every table",
     "### 8.2 "),
    ("V-8.5", "V-8.5_sessions_with_no_return.md", "### 8.5 ", "---"),
]
IC = ("IC", "IC_IMPLEMENTATION_CONVENTIONS.md")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(path):
    with open(path, "rb") as f:
        return f.read()


def extract(lines, start, end):
    """Verbatim text from the heading that begins with `start` up to `end`."""
    hits = [i for i, l in enumerate(lines) if l.startswith(start)]
    if len(hits) != 1:
        raise SystemExit("heading %r found %d times" % (start, len(hits)))
    i = hits[0]
    j = i + 1
    while j < len(lines):
        if (end == "---" and lines[j].strip() == "---") or (
                end != "---" and lines[j].startswith(end)):
            break
        j += 1
    else:
        raise SystemExit("no end %r for %r" % (end, start))
    return i + 1, j, "\n".join(lines[i:j]).rstrip() + "\n"


def setting(value, state, decision, alternatives=(), not_built=(), where=""):
    return {"value": value, "state": state, "decision": decision,
            "defined_alternatives": list(alternatives),
            "alternatives_state": DA if alternatives else None,
            "not_built": list(not_built), "defined_in": where}


EQUITY = setting("compound", PD, "H-17 (a), (b)", ["fre"],
                 ["carry the last equity", "restart from the starting capital",
                  "stop at the first unpriced session"], "SPEC §0.3")
OPENING = setting("by_cause", PD, "H-15", ["unpriced_any"], [], "SPEC §2.7")
LIFE = setting("F-AX3", PD, "H-11", ["SG-reopen", "SG-nextbar"],
               ["a lifetime in minutes"], "SPEC §2.5")
NOTRADE = setting("zero_no_fill", PD, "H-12", ["nextbar_fill", "unpriced"], [],
                  "SPEC §2.5")
PAPERGAP = setting("as_exec", PD, "H-18", [],
                   ["rows present", "any missing bar unpriced"],
                   "SPEC §2.5, §2.6")
WINDOW = setting("W-substitute", PD, "H-07 (a)", ["W-strict"],
                 ["passing over data gaps", "a carried price in the window"],
                 "SPEC §4.5")
STRICT = setting("exit", PD, "H-07 (c)", ["hold"],
                 ["close only when beyond VWAP"], "SPEC §4.5")
VOLWIN = setting("V-consecutive", PD, "H-07 (b)", [], ["V-span", "V-scaled"],
                 "SPEC §4.9")
PCRULE = setting("carry_verified", PD, "H-16", ["strict"],
                 ["the official daily close"], "SPEC §4.8")

RUN_CLASS = {"paper": "baseline_replication", "nb": "source_reconciliation",
             "code": "source_reconciliation", "exec": "execution_evaluation"}

MANIFEST_EXEC = {
    "margin_scenarios": {
        "values": ["M-1x", "M-maint-ref"], "state": PD, "decision": "H-05",
        "defined_alternatives": [], "alternatives_state": None,
        "not_built": ["M-broker-written"]},
    "cost_model": {
        "value": "CM-bar", "state": PD, "decision": "H-08",
        "scenarios": ["Gross", "Paper cost", "S1", "S2"],
        "defined_alternatives": ["Grid, at the levels of VAL §5"],
        "alternatives_state": DA, "not_built": ["CM-quote", "EQ"],
        "note": "Scenario labels only. No hurdle, cost range or horizon is set."},
}


def manifest_exec(maint):
    """The two fields a run sets, with the caps of each margin scenario (SPEC 3)."""
    m = json.loads(json.dumps(MANIFEST_EXEC))
    m["margin_scenarios"]["cap_table"] = {"M-1x": ["1.00", "1.00"], "M-maint-ref": maint}
    return m


def build():
    raw = read(REGISTER)
    lines = raw.decode("utf-8").split("\n")
    register = {"file": "06_final_reconciliation/supporting/"
                        "FINAL_STRATEGY_SPEC_REGISTER.md",
                "revision": REVISION, "sha256": sha(raw)}
    vraw = read(PROTOCOL)
    vlines = vraw.decode("utf-8").split("\n")
    out, mods = {}, {}
    for mid, fn, a, b in MODULES + MODULES_VAL:
        val = mid.startswith("V-")
        i, j, text = extract(vlines if val else lines, a, b)
        body = ("<!-- Rule module %s. Prototype, provisional configuration.\n"
                "     Verbatim extract of the %s, revision %s, lines %d to %d.\n"
                "     Do not edit: change the source and rebuild. -->\n\n%s"
                % (mid, "validation protocol" if val else "register", REVISION, i, j,
                   text)).encode("utf-8")
        out["rules/" + fn] = body
        mods[mid] = {"id": mid, "file": "rules/" + fn, "sha256": sha(body)}
    ic = read(os.path.join(SPECS, "rules", IC[1]))
    mods["IC"] = {"id": "IC", "file": "rules/" + IC[1], "sha256": sha(ic)}
    for spec in spec_table():
        out[spec["id"] + ".md"] = render(spec, mods, register).encode("utf-8")
    manifest = {
        "label": LABEL, "version": VERSION, "register": register,
        "protocol": {"file": "06_final_reconciliation/supporting/"
                             "FINAL_VALIDATION_PROTOCOL.md",
                     "revision": REVISION, "sha256": sha(vraw)},
        "rule_modules": [mods[m[0]] for m in MODULES + MODULES_VAL]
        + [mods["IC"]],
        "specs": [{"spec_id": s["id"], "file": s["id"] + ".md",
                   "sha256": sha(out[s["id"] + ".md"])} for s in spec_table()],
    }
    out["MANIFEST.json"] = (json.dumps(manifest, indent=1, ensure_ascii=False)
                            + "\n").encode("utf-8")
    return out


A_COMMON = ["R-0.0", "R-0.3"]
A_PAPER = A_COMMON + ["R-1.1", "R-1.5", "R-2.5", "R-2.6", "R-2.7",
                      "V-8.1", "V-8.5", "IC"]
A_NB = A_COMMON + ["R-1.3", "R-2.7", "IC"]
A_EXEC = A_COMMON + ["R-1.1", "R-1.5", "R-2.1", "R-2.2", "R-2.3", "R-2.4",
                     "R-2.5", "R-2.6", "R-2.7", "R-3", "R-5.1", "R-5.2",
                     "R-5.4", "V-8.1", "V-8.5", "IC"]
B_BASE = A_COMMON + ["R-4.1", "R-4.2", "R-4.3", "R-4.4"]
B_PAPER = B_BASE + ["R-2.5", "R-2.6", "R-2.7", "R-4.5", "R-4.8",
                    "V-8.1", "V-8.5", "IC"]
B_EXEC = B_BASE + ["R-2.1", "R-2.3", "R-2.5", "R-2.6", "R-2.7", "R-3", "R-4.5", "R-4.6",
                   "R-4.8", "R-5.1", "R-5.2", "R-5.4", "V-8.1", "V-8.5",
                   "IC"]
B_CODE = B_BASE + ["R-2.5", "R-2.7", "R-4.5", "R-4.8", "R-4.9", "R-4.10", "V-8.5", "IC"]


def spec_table():
    t = []

    def paper_a(sid, inst, target):
        test = {"touch": "The target is filled when a bar **touches** it: long "
                         "`H[b] ≥ T`, short `L[b] ≤ T`.",
                "through": "The target is filled only when a bar trades **through** "
                           "it: long `H[b] > T`, short `L[b] < T`."}[target]
        t.append({
            "id": sid, "strategy": "A", "family": "paper", "instrument": inst,
            "modules": A_PAPER + (["R-1.2"] if inst == "TQQQ" else []),
            "fixed": {"A_0": "25000", "risk_fraction": "0.01", "cap": "4",
                      "target_R": "10", "target_test": target,
                      "commission_per_share": "0.0005", "slippage": "0",
                      "entry_bar": "09:35", "exit_scan_from": "09:35"},
            "settings": {"equity_rule": EQUITY, "opening_gap_record": OPENING,
                         "paper_gap_rule": PAPERGAP, "lifetime_rule": LIFE,
                         "notrade_record": NOTRADE},
            "reading": [
                "SPEC §1.1 is the rule set. " + test,
                "All prices, the direction included, are %s's own one-minute bars."
                % inst,
                "Bars 09:30 to 09:35 are opening inputs (SPEC §2.7). A bar missing "
                "after the entry follows SPEC §2.6, read as `paper_gap_rule = "
                "as_exec`; a price taken from a bar that exists is this file's own.",
                "The entry bar 09:35 is an opening input and never a missing fill "
                "reference, so no opening order of this file reaches SPEC §2.5. "
                "`lifetime_rule` and `notrade_record` are carried and have no "
                "effect.",
                "The two target variants differ in the target test and in nothing "
                "else. Neither was chosen by result.",
                "The cap of 4 is `M-paper` of SPEC §3: a figure of the source, fixed in "
                "this file. It is not a margin scenario that a run can select.",
            ]})
    for inst, a in (("QQQ", "A1"), ("TQQQ", "A2")):
        for tg in ("touch", "through"):
            paper_a("%s-paper.%s" % (a, tg), inst, tg)

    for year, tgt, test, early in (
            ("2025", "inf", "strictly through", "kept"),
            ("2026", "10", "touch", "removed")):
        t.append({
            "id": "A-nb" + year, "strategy": "A", "family": "nb",
            "instrument": "TQQQ", "modules": A_NB,
            "fixed": {"A_0": "25000", "risk_fraction": "0.01", "cap": "4",
                      "target_test": test, "commission_per_share": "0.0005",
                      "bars_after_early_close": early,
                      "arithmetic": "IEEE double, coded order"},
            "settings": {"target_R": setting(tgt, ST, None, where="SPEC §1.3")},
            "reading": ([
                "`target_R` is `inf`: the notebook as coded has no target. That is a "
                "source fact and has no alternative. The strict target test in the code "
                "is reached only by a test input (IC-06, IC-89), which no ordinary run "
                "can carry."] if year == "2025" else []) + [
                "The %s column of SPEC §1.3, as coded. IC-04 and IC-05 add the "
                "share count and the short-day test." % year,
                "Rows are counted, not clock minutes. The day's rows are those "
                "from 09:30 to 15:59" + (
                    ", early closes included." if year == "2025" else
                    "; on an early-close day the rows at or after the calendar "
                    "close are removed first."),
                "Equity follows the notebook (SPEC §0.3, last paragraph on the "
                "Strategy A notebook files). This file has no unpriced session.",
                "A missing opening bar changes which rows are used and nothing "
                "else. `opening_gap_record` does not apply.",
            ]})

    for a, inst in (("A1", "QQQ"), ("A2", "TQQQ")):
        t.append({
            "id": a + "-exec", "strategy": "A", "family": "exec",
            "instrument": inst, "modules": A_EXEC,
            "fixed": {"A_0": "25000", "risk_fraction": "0.01",
                      "target_R": "10", "target_test": "through by one tick",
                      "tick": "0.01", "entry_levels": ["E0", "E1", "E2"],
                      "level_of_record": "E1",
                      "stop_exit_of_record": "SX-next"},
            "settings": {"equity_rule": EQUITY, "opening_gap_record": OPENING,
                         "lifetime_rule": LIFE, "notrade_record": NOTRADE},
            "manifest": manifest_exec(["4.00", "3.33"] if inst == "QQQ"
                                      else ["1.33", "1.11"]),
            "reading": [
                "SPEC §2 is the rule set. From §1.1 it takes the opening range, "
                "the direction and the stop; the entry, the size, the target and "
                "the costs are those of §2 and §5.",
                "All prices are %s's own one-minute bars, as traded." % inst,
                "`E1` is the bar-only result of record and a next-bar-open proxy, "
                "not a fill. `E0` is idealised. `E2` is a `sensitivity`.",
                "SPEC §2.6 is built as written (F-AX4, pending H-14).",
                "The short-sale restriction is built at its default, no short "
                "entry. The entry-taken sensitivity of SPEC §2.3 and the "
                "scheduled exit at the last bar's open are not in the "
                "configuration register and are not built.",
                "`f` is 0 and flagged as unset: no broker is named.",
            ]})

    def b(sid, family, modules, fixed, settings, reading, manifest=None, follows=None):
        t.append({"id": sid, "strategy": "B", "family": family,
                  "instrument": "SPY", "modules": modules, "fixed": fixed,
                  "settings": settings, "reading": reading,
                  "manifest": manifest, "follows": follows or {}})
    vol_follows = {"vol_returns": "vol_window_rule", "vol_divisor": "vol_window_rule"}
    bset = {"equity_rule": EQUITY, "opening_gap_record": OPENING,
            "pc_rule": PCRULE, "window_rule": WINDOW,
            "strict_undefined_action": STRICT, "lifetime_rule": LIFE,
            "notrade_record": NOTRADE}
    pset = dict(bset, paper_gap_rule=PAPERGAP)
    pfix = {"A_0": "100000", "commission_per_share": "0.0035",
            "slippage_per_share": "0.001", "fill": "close of the decision bar",
            "previous_close": "raw", "window": 14}
    common_paper = [
        "Fills are at `p[τ]`, the decision bar's own close, with $0.001 a share "
        "of slippage against the order and $0.0035 a share of commission, on "
        "every order, the final exit included.",
        "The previous close is raw: no dividend step.",
        "A bar missing inside the session follows SPEC §2.6, read as "
        "`paper_gap_rule = as_exec`. The fill reference of a decision is the "
        "decision bar; when it is missing the order follows SPEC §2.5 at that "
        "minute.",
    ]
    b("B0-paper", "paper", B_PAPER, dict(pfix, position_rule="B0", sizing="floor(A/Oday)"),
      pset, ["The position rule is `B0-paper` of SPEC §4.2: always reversing, "
             "never flat again before the close.",
             "This file reads no VWAP. A missing bar that is only a VWAP input "
             "does not affect it."] + common_paper)
    b("B1-paper", "paper", B_PAPER, dict(pfix, position_rule="B1-paper", sizing="floor(A/Oday)"),
      pset, ["The position rule is `B1-paper` of SPEC §4.2, with F-B4.",
             "This file reads VWAP. SPEC §2.6 applies at the level of the file: "
             "an unknown VWAP leaves the decision unevaluated even when the file "
             "is flat."] + common_paper)
    b("B2-paper", "paper", B_PAPER + ["R-4.9"],
      dict(pfix, position_rule="B1-paper", sizing="floor(A*min(4, 0.02/sd)/Oday)",
           vol_target="0.02", cap="4", vol_returns=14, vol_divisor=13),
      dict(pset, vol_window_rule=VOLWIN),
      ["The signal is that of `B1-paper`. Only the share count differs: SPEC "
       "§4.3 and §4.9.",
       "The cap of 4 is `M-paper` of SPEC §3: a figure of the source, fixed in this "
       "file. It is not a margin scenario that a run can select."] + common_paper,
      follows=vol_follows)

    cfix = {"A_0": "100000", "commission_per_share": "0.0035",
            "min_commission_per_order": "0.35",
            "arithmetic": "IEEE double, coded order", "position_rule": "B1-code"}
    for sid, lang, siz in (
            ("B1-code-py", "py", "full_notional"),
            ("B1-code-matlab", "matlab", "full_notional"),
            ("B2-code-py", "py", "vol_target"),
            ("B2-code-matlab", "matlab", "vol_target")):
        b(sid, "code", B_CODE,
          dict(cfix, listing="Python" if lang == "py" else "MATLAB",
               sizing_type=siz, target_vol="0.02", max_leverage="4",
               skip_test="every sigma_open of the day is missing" if lang == "py"
               else "the first sigma_open of the day is missing",
               rounding="half to even" if lang == "py" else "half away from zero",
               volatility=None if siz == "full_notional" else (
                   "14 returns, days k-15 to k-2 of the file, divisor 13"
                   if lang == "py" else
                   "15 returns, days k-15 to k-1 of the file, divisor 14")),
          {"code_file_other_output": {
              "value": "off", "state": PD, "decision": "the F-B12 confirmation",
              "defined_alternatives": [], "alternatives_state": None,
              "not_built": ["SPEC §4.10 rule 7 outside the reconciliation table"],
              "defined_in": "SPEC §4.10"}},
          ["The %s listing as printed whole, with `sizing_type = \"%s\"`."
           % ("Python" if lang == "py" else "MATLAB", siz),
           "The minute of day counts from 1 at 09:30. A row is a decision row "
           "when that count is a multiple of 30: bars 09:59, 10:29, … 15:59.",
           "The previous close is that of the last row of the previous day in the "
           "file, less the dividend dated on the day being traded, zero when none "
           "is recorded.",
           "The bands are `max(open, previous close)·(1 + sigma_open)` and "
           "`min(open, previous close)·(1 − sigma_open)`, evaluated at every row.",
           "VWAP is the running sum of volume × (high + low + close)/3 over the "
           "running sum of volume, over the day's rows.",
           "This file produces its reconciliation table only. Everything that "
           "rests on F-B12 is withheld."])

    eset = dict(bset)
    for n in ("1", "2"):
        for rd in ("text", "code"):
            mods = B_EXEC + (["R-4.9"] if n == "2" else [])
            fixed = {"A_0": "100000", "window": 14,
                     "position_rule": "B1-paper" if rd == "text" else "B1-code",
                     "previous_close": "raw" if rd == "text"
                     else "less the cash dividend on the ex-dividend date",
                     "entry_levels": ["E0", "E1"], "level_of_record": "E1",
                     "sizing": "floor(A/Oday)" if n == "1"
                     else "floor(A*min(cap_d, 0.02/sd)/Oday), by side"}
            if n == "2":
                fixed.update(vol_target="0.02", vol_returns=14, vol_divisor=13)
            s = dict(eset, signal_reading={
                "value": rd, "state": PD, "decision": "H-06",
                "defined_alternatives": [], "alternatives_state": None,
                "not_built": [], "defined_in": "SPEC §4.6",
                "note": "Both readings are built as separate files."})
            if n == "2":
                s["vol_window_rule"] = VOLWIN
            b("B%s-exec.%s" % (n, rd), "exec", mods, fixed, s,
              ["SPEC §4.6 is the rule set, in the `.%s` reading: the `%s` "
               "position rule and the %s previous close."
               % (rd, "B1-paper" if rd == "text" else "B1-code",
                  "raw" if rd == "text" else "dividend-adjusted"),
               "`E1` is the bar-only result of record and a next-bar-open proxy, "
               "not a fill. `E0` is idealised. `E2` is not defined.",
               "The final exit is a scheduled market exit at the close of the "
               "last regular bar, at cost `s_out`.",
               ("The share count is one figure for the day." if n == "1" else
                "The share count is formed once a day for each side, from "
                "`cap_d` of that side."),
               "SPEC §2.6 is built as written (F-BX1, pending H-14)."],
              manifest_exec(["4.00", "3.33"]),
              dict(vol_follows if n == "2" else {}, position_rule="signal_reading",
                   previous_close="signal_reading"))
    return t


def render(s, mods, register):
    cfg = {
        "spec_id": s["id"], "spec_version": VERSION, "label": LABEL,
        "gate": "S1 draft; not a freeze", "run_class": RUN_CLASS[s["family"]],
        "strategy": s["strategy"], "family": s["family"],
        "instrument": s["instrument"], "register": register,
        "fixed": s["fixed"], "fixed_state": ST,
        "fixed_follows_setting": s.get("follows") or {},
        "settings": s["settings"],
        "manifest_fields": s.get("manifest"),
        "rule_modules": [mods[m] for m in s["modules"]],
    }
    L = ["# %s" % s["id"], "",
         "**Prototype, provisional configuration.** Specification draft, version "
         "%s, 30 December 2026. Not frozen. Run class `%s`; %s, synthetic bars "
         "only." % (VERSION, RUN_CLASS[s["family"]], s["instrument"]), "",
         "The rules of this file are the configuration block, the reading below "
         "it, and the rule modules it lists. The modules are verbatim extracts of "
         "the register and the validation protocol. The hash of this file covers all three.", "",
         "## Configuration", "", "```json",
         json.dumps(cfg, indent=1, ensure_ascii=False), "```", "",
         "## Reading", ""]
    L += ["- " + r for r in s["reading"]]
    open_ = [(k, v) for k, v in s["settings"].items() if v["state"] == PD]
    if open_:
        L += ["", "## Open settings", "",
              "None of these is approved. The value is the one this file uses "
              "until you decide.", "",
              "| Setting | Value | State | Waits for | Defined alternatives, "
              "unregistered | Not built |", "|---|---|---|---|---|---|"]
        for k, v in open_:
            L.append("| `%s` | `%s` | %s | %s | %s | %s |" % (
                k, v["value"], v["state"], v["decision"],
                ", ".join("`%s`" % a for a in v["defined_alternatives"]) or "—",
                "; ".join(v["not_built"]) or "—"))
    L += ["", "Every entry of `fixed` is SETTLED: a source fact, or a rule an earlier "
          "review accepted. An entry named in `fixed_follows_setting` is the consequence "
          "of that open setting and is as open as it is. The conventions `IC-01` onward "
          "are not settings and have no state: each is provisional, and your review of "
          "this file is where you accept or change it."]
    if s.get("manifest"):
        L += ["", "Set in the run and not in this file, and open as well: the "
              "margin scenario (H-05) and the cost scenario (H-08). `M-1x` and "
              "`M-maint-ref` run side by side and no broker is named."]
    L += ["", "## Rule modules", "", "| Module | File | SHA-256 |", "|---|---|---|"]
    for m in s["modules"]:
        L.append("| %s | `%s` | `%s` |" % (m, mods[m]["file"], mods[m]["sha256"]))
    return "\n".join(L) + "\n"


def main():
    out = build()
    if "--check" in sys.argv:
        bad = 0
        for fn, body in sorted(out.items()):
            p = os.path.join(SPECS, fn)
            if not os.path.exists(p) or read(p) != body:
                print("DIFFERS", fn)
                bad += 1
        print("%d files checked, %d differ" % (len(out), bad))
        sys.exit(1 if bad else 0)
    os.makedirs(os.path.join(SPECS, "rules"), exist_ok=True)
    for fn, body in out.items():
        with open(os.path.join(SPECS, fn), "wb") as f:
            f.write(body)
    print("%d files written, %d specifications" % (len(out), len(spec_table())))


if __name__ == "__main__":
    main()
