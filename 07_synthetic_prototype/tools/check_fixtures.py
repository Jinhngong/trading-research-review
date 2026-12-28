#!/usr/bin/env python3
"""Check fixture files for form and coverage. Holds no trading rule and runs none.

Prototype, provisional configuration.

    python3 tools/check_fixtures.py [A-5 B-12 ...]
"""
import collections
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import fixture_format as ff            # noqa: E402
from jsonschema_mini import check      # noqa: E402

LOAD = lambda n: json.load(open(os.path.join(ROOT, "schemas", n), encoding="utf-8"))
SESSION_KEYS = set("""date status equity_status A net ret flags unpriced_context
direction stop P_ref R_plan size_rule Oday pc_status PC_raw PC vol_window_status
sigma_d vol_dates aum stop_ratio row literal_row literal_input_status
literal_aum_source aum_read shares orders gross commission spy_dvol
prev_close_adjusted labels""".split())
TRADE_KEYS = set("""date side shares entry_bar entry_ref entry_price entry_class stop
target exit_bar exit_ref exit_price exit_class exit_type stop_exit_ref
result_per_share net R_real R_budget R_stop adv_exit_ref adv_exit_price adv_net
account_risk entry_participation exit_participation flags""".split())
DECISION_KEYS = set("""p sigma UB LB vwap band_window_status window_dates passed_over
position_before action flags signal""".split())
ORDER_KEYS = set("""date kind side shares decision_bar_end_ts data_available_ts
decision_ts order_submit_ts order_live_ts fill_ref_bar_start_ts lifetime_rule
entry_expiry_ts outcome gap_class fill_ts ref_price fill_class equity_status""".split())
CELL_KEYS = set("""class n_sessions n_priced n_unpriced n_warmup unpriced_own
unpriced_equity_only equity_unknown_from recovered headline descriptive or_low
or_high withheld band_vwap flag_sessions""".split())


def listed():
    t = open(os.path.join(ROOT, "fixtures", "FIXTURE_LIST.md"), encoding="utf-8").read()
    return re.findall(r"^\| ([AB]-(?:\d+|Q1)) \|", t, re.M)


def supplement():
    """Rows added after the audit. They are not in VAL section 2."""
    t = open(os.path.join(ROOT, "fixtures", "SUPPLEMENT_LIST.md"), encoding="utf-8").read()
    return re.findall(r"^\| (S-\d+) \|", t, re.M)


def unknown_keys(e):
    out = []
    for d, s in e.get("sessions", {}).items():
        out += ["sessions.%s.%s" % (d, k) for k in s if k not in SESSION_KEYS]
    for i, s in enumerate(e.get("trades", [])):
        out += ["trades[%d].%s" % (i, k) for k in s if k not in TRADE_KEYS]
    for d, x in e.get("decisions", {}).items():
        for tau, s in x.items():
            out += ["decisions.%s.%s.%s" % (d, tau, k) for k in s
                    if k not in DECISION_KEYS]
    for i, s in enumerate(e.get("orders", [])):
        out += ["orders[%d].%s" % (i, k) for k in s if k not in ORDER_KEYS]
    out += ["cell.%s" % k for k in e.get("cell", {}) if k not in CELL_KEYS]
    return out


def main():
    fs, ins, rs = LOAD("fixture.schema.json"), LOAD("input.schema.json"), LOAD("run.schema.json")
    ids = rs and fs["properties"]["cases"]["items"]["properties"]["runs"]["items"][
        "properties"]["specs"]["items"]["enum"]
    want = sys.argv[1:] or listed() + supplement()
    bad, seen = 0, collections.Counter()
    questions = []
    for fx in want:
        p = os.path.join(ROOT, "fixtures", fx[0], fx + ".json")
        if not os.path.exists(p):
            print("MISSING  %s" % fx)
            bad += 1
            continue
        errs = []
        try:
            o = json.load(open(p, encoding="utf-8"))
            errs += check(o, fs)
            covered = {s for n in o["not_applicable"] for s in n["specs"]}
            for c in o["cases"]:
                x = ff.expand(c["input"])
                errs += ["%s: %s" % (c["case"], e) for e in check(x, ins)]
                for r in c["runs"]:
                    covered |= set(r["specs"])
                    for sid in r["specs"]:
                        run = ff.full_run(c, dict(r["run"], spec_id=sid))
                        errs += ["%s/%s: %s" % (c["case"], sid, e)
                                 for e in check(run, rs)]
                        seen["expected outputs"] += 1
                    errs += ["%s: unknown output field %s" % (c["case"], k)
                             for k in unknown_keys(r["expect"])]
                    if not r["expect"]:
                        errs.append("%s: empty expectation" % c["case"])
                seen["cases"] += 1
            miss = [s for s in ids if s not in covered]
            if miss:
                errs.append("no run and no reason for: " + ", ".join(miss))
            questions += [(fx, q) for q in o["spec_questions"]]
            seen["withheld notes"] += len(o["withheld"])
        except (ValueError, KeyError, TypeError) as ex:
            errs.append("%s: %s" % (type(ex).__name__, ex))
        seen["fixtures"] += 1
        if errs:
            bad += 1
            print("BAD      %s" % fx)
            for e in errs[:12]:
                print("         " + e)
    print("%d fixture files, %d cases, %d expected outputs, %d withheld notes; "
          "%d with problems or missing" % (
              seen["fixtures"], seen["cases"], seen["expected outputs"],
              seen["withheld notes"], bad))
    for fx, q in questions:
        print("QUESTION %s: %s" % (fx, q))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
