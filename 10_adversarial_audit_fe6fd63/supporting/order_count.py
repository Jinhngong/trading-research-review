"""Auditor's check of REPORTING_REQUIREMENTS row 2.7 as corrected on 1 Jan 2027 (T-76), synthetic
fixture inputs only: is 'filled orders + one per scheduled exit' equal to two per trade in an -exec file?"""
import copy, glob, json, os, sys, collections
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "07_synthetic_prototype")
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]; os.chdir(ROOT); sys.dont_write_bytecode = True
import fixture_format as ff
from engine import run as engine
D = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
def tally(strategy, sids):
    tot = collections.Counter(); outcomes = collections.Counter(); exits = collections.Counter()
    for f in sorted(glob.glob("fixtures/%s/*.json" % strategy)):
        for c in json.load(open(f))["cases"]:
            for sid in sids:
                q = {"spec_id": sid, "entry_level": "E1", "delays": D, "cost": {"scenario": "S1"}, "margin": {"scenario": "M-maint-ref"}}
                if strategy == "A": q["lambda_stop"] = "1"
                try:
                    o = engine(ff.expand(copy.deepcopy(c["input"])), ff.full_run(c, q))
                except Exception as e:
                    tot["error"] += 1; continue
                if o.get("status") != "completed": tot["not completed"] += 1; continue
                tot["runs"] += 1; tot["trades"] += len(o["trades"])
                for r in o["orders"]: outcomes[r["outcome"]] += 1
                for t in o["trades"]: exits[str(t.get("exit_type"))] += 1
    return tot, outcomes, exits
for strategy, sids in (("B", ["B1-exec.text", "B2-exec.code"]), ("A", ["A1-exec", "A2-exec"])):
    tot, outcomes, exits = tally(strategy, sids)
    print(strategy, dict(tot)); print("  order outcomes:", dict(outcomes)); print("  trade exit types:", dict(exits))
