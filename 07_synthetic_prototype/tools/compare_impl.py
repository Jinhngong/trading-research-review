#!/usr/bin/env python3
"""Compare two implementations on random synthetic sets (gate S4).

    python3 tools/compare_impl.py [--sets ordinary|rare|boundary] --seeds 0:16 [--out FILE]

Prototype, provisional configuration. Agreement means the two programs read the
specification alike. It is not evidence about the strategy.
"""
import argparse
import collections
import importlib
import json
import multiprocessing as mp
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE), HERE]
import runs                                     # noqa: E402
import synthetic                                # noqa: E402
import compare                                  # noqa: E402
from compare import differences                 # noqa: E402

KEYS = ("status", "refusal", "sessions", "trades", "decisions", "orders", "cell")
TROUBLE = ("none", "verified", "verified", "mixed")


def one(job):
    seed, impl, path, sets = job
    if path and path not in sys.path:
        sys.path.insert(0, path)
    first = importlib.import_module("engine").run
    second = importlib.import_module(impl).run
    data = (synthetic.rare_dataset(seed) if sets == "rare" else
            synthetic.boundary_dataset(seed) if sets == "boundary" else
            synthetic.dataset(seed, trouble=TROUBLE[seed % 4]))
    out, counts, used = [], collections.Counter(), collections.Counter()
    make = runs.run_list if sets == "ordinary" else runs.rare_run_list
    for r, test in make(data, random.Random(seed)):
        a = first(data, r, test_inputs=test)
        used[json.dumps(dict({k: r[k] for k in ("spec_id", "entry_level", "overrides", "cost",
                                                "margin", "delays", "lambda_stop")},
                             test_inputs=test), sort_keys=True)] += 1
        try:
            b = second(data, r, test_inputs=test)
            d = [x for k in KEYS for x in differences(a.get(k), b.get(k), k)]
        except Exception as e:
            d = ["%s: %s" % (type(e).__name__, e)]
        for s in a.get("sessions", ()):                 # what the set really exercised
            counts.update("flag " + f for f in s["flags"])
        for t in a.get("trades", ()):
            if t["exit_bar"] == t["entry_bar"]:
                counts["exit in the entry's bar: " + t["exit_type"]] += 1
        counts["runs with test inputs"] += test is not None
        for q in a.get("orders", ()):
            counts["order " + q["outcome"]] += 1
        counts["runs"] += 1
        counts["trades"] += len(a.get("trades", ()))
        counts["sessions"] += len(a.get("sessions", ()))
        counts["decisions"] += len(a.get("decisions", ()))
        counts["orders"] += len(a.get("orders", ()))
        if d:
            out.append({"seed": seed, "spec": r["spec_id"], "overrides": r["overrides"],
                        "entry_level": r["entry_level"], "run": r, "test_inputs": test, "n": len(d),
                        "differences": d[:12]})
    return out, counts, used


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--impl", default="independent")
    a.add_argument("--path")
    a.add_argument("--seeds", default="0:20")
    a.add_argument("--sets", default="ordinary", choices=["ordinary", "rare", "boundary"],
                   help="rare: sets built from rare events. boundary: gaps that end next to the "
                        "close or to a decision. Both use random setting combinations")
    a.add_argument("--out")
    a.add_argument("--show", type=int, default=12)
    a = a.parse_args()
    lo, hi = map(int, a.seeds.split(":"))
    with mp.Pool(max(1, (os.cpu_count() or 2) - 5)) as pool:
        res = pool.map(one, [(s, a.impl, a.path, a.sets) for s in range(lo, hi)], chunksize=1)
    bad = [x for r, _, _ in res for x in r]
    counts = sum((c for _, c, _ in res), collections.Counter())
    used = sum((u for _, _, u in res), collections.Counter())
    for x in bad[:a.show]:
        print("seed %d  %-18s %s %s" % (x["seed"], x["spec"], x["overrides"],
                                        x["entry_level"] or ""))
        for d in x["differences"][:4]:
            print("     " + d)
    print("%d data sets, %d runs, %d sessions, %d decisions, %d orders, %d trades: "
          "%d runs differ" % (hi - lo, counts["runs"], counts["sessions"],
                              counts["decisions"], counts["orders"], counts["trades"],
                              len(bad)))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump({"label": "prototype, provisional configuration",
                       "specifications": compare.spec_version(),
                       "engine_sha256": compare.program_hash("engine"),
                       "second_program": a.impl,
                       "second_sha256": compare.program_hash(a.impl),
                       "seeds": a.seeds, "sets": a.sets,
                       "counts": dict(counts), "runs_that_differ": len(bad),
                       "differences": bad,
                       "settings_used": [dict(json.loads(k), runs=n)
                                         for k, n in sorted(used.items())]}, f, indent=1)
            f.write("\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
