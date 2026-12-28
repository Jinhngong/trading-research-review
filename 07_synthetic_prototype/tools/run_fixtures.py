#!/usr/bin/env python3
"""Run the fixtures against an implementation (gates S3 and S4).

    python3 tools/run_fixtures.py [--impl engine] [--path DIR] [--out FILE] [A-5 ...]

--impl is a package with run(data, run_spec); --path is put first on the import path.
Prototype, provisional configuration. A pass says that the implementation gives the
hand-worked output. It says nothing about any market.
"""
import argparse
import copy
import importlib
import json
import multiprocessing as mp
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, HERE]
import fixture_format as ff                     # noqa: E402
from check_fixtures import listed, supplement               # noqa: E402
import compare                                  # noqa: E402
from compare import differences, subset         # noqa: E402


def one(job):
    impl, path, fx = job
    if path and path not in sys.path:
        sys.path.insert(0, path)
    run = importlib.import_module(impl).run
    p = os.path.join(ROOT, "fixtures", fx[0], fx + ".json")
    if not os.path.exists(p):
        return fx, 0, [], "missing"
    with open(p, encoding="utf-8") as f:
        o = json.load(f)
    n, bad = 0, []
    for case in o["cases"]:
        data = ff.expand(case["input"])
        for i, r in enumerate(case["runs"]):
            for sid in r["specs"]:
                n += 1
                spec = ff.full_run(case, dict(r["run"], spec_id=sid))
                before = copy.deepcopy(data)
                try:
                    out = run(data, spec, test_inputs=copy.deepcopy(r.get("test_inputs")))
                    diff = subset(r["expect"], out)
                except Exception as e:
                    diff = ["%s: %s" % (type(e).__name__, e)]
                if data != before:
                    diff.append("the implementation changed its input")
                if diff:
                    bad.append({"fixture": fx, "case": case["case"], "run": i,
                                "spec": sid, "differences": diff})
    state = "no output expected" if not n else "pass" if not bad else "FAIL"
    return fx, n, bad, state


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--impl", default="engine")
    a.add_argument("--path")
    a.add_argument("--out")
    a.add_argument("--show", type=int, default=4)
    a.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 5))
    a.add_argument("fixtures", nargs="*")
    a = a.parse_args()
    jobs = [(a.impl, a.path, x) for x in a.fixtures or listed() + supplement()]
    with mp.Pool(a.workers) as pool:
        res = pool.map(one, jobs, chunksize=1)
    total = failed = 0
    states = {}
    for fx, n, bad, state in res:
        total += n
        failed += len(bad)
        states.setdefault(state, []).append(fx)
        for b in bad:
            print("%-5s %-28s %-18s run %d" % (fx, b["case"][:28], b["spec"], b["run"]))
            for d in b["differences"][:a.show]:
                print("        " + d)
    print("%s: %d expected outputs, %d differ" % (a.impl, total, failed))
    for k, v in sorted(states.items()):
        print("  %-20s %3d%s" % (k, len(v), "" if k == "pass" else "  " + " ".join(v)))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump({"label": "prototype, provisional configuration",
                       "implementation": a.impl, "specifications": compare.spec_version(),
                       "program_sha256": compare.program_hash(a.impl),
                       "settings": "each fixture file holds the runs it was compared on",
                       "expected_outputs": total,
                       "differ": failed, "fixtures": {fx: s for fx, _, _, s in res},
                       "failures": [b for r in res for b in r[2]]}, f, indent=1)
            f.write("\n")
    sys.exit(1 if failed or states.get("missing") else 0)


if __name__ == "__main__":
    main()
