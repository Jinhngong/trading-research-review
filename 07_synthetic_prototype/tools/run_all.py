#!/usr/bin/env python3
"""Run every check and keep a record of each command. Prototype, provisional configuration.

    python3 tools/run_all.py PART ...     run these parts, one after another
    python3 tools/run_all.py --list       show the parts and their commands
    python3 tools/run_all.py --log        write reports/RUN_LOG.md from the records

Each part is one command. Its record holds the command, the exit code, the time, the last
lines it printed and the hashes of the inputs it ran on. --log refuses to write when a part
is missing, or when two parts ran on different inputs.
"""
import datetime as dt
import glob
import hashlib
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
KEEP = os.path.join(ROOT, "reports", "runs")
WORK = os.environ.get("MUTANT_DIR") or os.path.join(tempfile.gettempdir(), "planted_faults")
CMP = "tools/compare_impl.py --sets %s --seeds %s --show 5 --out reports/compare_%s.json"
PARTS = {                                               # name: (what it shows, command, lines): the last
                                                        # lines go in the log, or if below 0 the first
    "specs": ("Specification files are the text of folder 06, unchanged",
              "tools/build_specs.py --check", 1),
    "states": ("Every setting has one of the four states and no label has two (IC-94); "
               "wrong labels, contradictions and wrong blocks are planted",
               "tools/check_states.py", 4),
    "validators": ("Both programs, the schema and the state checker give one verdict on every "
                   "form of `manifest_fields` and on every spelling of a label, and both programs "
                   "on every list of entry levels (IC-94)",
                   "tests/validators.py", 7),
    "forms": ("Fixture files have the required form", "tools/check_fixtures.py", -1),
    "fixtures-engine": ("Expected outputs of the fixtures, primary engine",
                        "tools/run_fixtures.py --impl engine --workers 6 "
                        "--out reports/fixtures_engine.json", 4),
    "fixtures-independent": ("The same, independent implementation",
                             "tools/run_fixtures.py --impl independent --workers 6 "
                             "--out reports/fixtures_independent.json", 4),
    "own-tests": ("The independent implementation's own tests",
                  "-m unittest discover -s independent/tests -t . -q", 3),
    "compare-ordinary": ("Both programs on ordinary data sets, every defined setting",
                         CMP % ("ordinary", "0:16", "ordinary"), 6),
    "compare-rare": ("Both programs on sets built from rare events, random settings",
                     CMP % ("rare", "200:224", "rare"), 6),
    "compare-boundary": ("Both programs on gaps that end next to the close or to a decision",
                         CMP % ("boundary", "400:424", "boundary"), 6),
    "causality-engine": ("Assertions of VAL 3, primary engine with its ledger",
                         "tests/causality.py --impl engine --workers 7 "
                         "--out reports/causality_engine.json", 1),
    "causality-independent": ("The same, independent implementation, which has no ledger",
                              "tests/causality.py --impl independent --workers 7 "
                              "--out reports/causality_independent.json", 1),
    "frozen-engine": ("A changed value in a frozen file stops the program or changes its "
                      "result (IC-94), primary engine",
                      "tests/frozen_values.py --impl engine --workers 6 "
                      "--out reports/frozen_engine.json", 4),
    "frozen-independent": ("The same, independent implementation",
                           "tests/frozen_values.py --impl independent --workers 6 "
                           "--out reports/frozen_independent.json", 4),
    "faults-causality": ("Planted faults the causality tests must catch",
                         "tests/mutants.py {work}/a causality", 1),
    "faults-fixtures": ("Planted faults the fixtures must catch",
                        "tests/mutants.py {work}/b fixtures", 1),
    "faults-frozen": ("Planted faults the frozen-values test must catch",
                      "tests/mutants.py {work}/c frozen", 1),
}


def sha(paths):
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(os.path.relpath(p, ROOT).encode() + b"\0")
        with open(p, "rb") as f:
            h.update(hashlib.sha256(f.read()).digest())
    return h.hexdigest()


def inputs():
    g = lambda *p: [x for q in p for x in glob.glob(os.path.join(ROOT, q), recursive=True)
                    if os.path.isfile(x)]
    return {"specs/": sha(g("specs/**/*")), "schemas/": sha(g("schemas/*")),
            "engine/": sha(g("engine/*.py")), "independent/": sha(g("independent/*.py")),
            "independent/tests/": sha(g("independent/tests/*.py")),
            "fixtures/": sha(g("fixtures/*/*.json")),
            "tools/ and tests/": sha(g("tools/*.py", "tests/*.py"))}


def run(name):
    what, cmd, _ = PARTS[name]
    before, start = inputs(), dt.datetime.now()
    r = subprocess.run([sys.executable] + cmd.format(work=WORK).split(), cwd=ROOT,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    lines = r.stdout.rstrip("\n").split("\n")
    rec = {"part": name, "shows": what, "command": "python3 " + cmd.format(work="WORKDIR"),
           "exit_code": r.returncode, "started": start.isoformat(" ", "seconds"),
           "seconds": round((dt.datetime.now() - start).total_seconds()),
           "python": sys.version.split()[0], "inputs": before,
           "inputs_changed_while_running": before != inputs(),
           "output_sha256": hashlib.sha256(r.stdout.encode()).hexdigest(), "output": lines}
    os.makedirs(KEEP, exist_ok=True)
    with open(os.path.join(KEEP, name + ".json"), "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1, ensure_ascii=False)
        f.write("\n")
    print("%-22s exit %d  %4d s  %s" % (name, r.returncode, rec["seconds"], lines[-1][:150]))
    return r.returncode


def log():
    recs = []
    for name in PARTS:
        p = os.path.join(KEEP, name + ".json")
        if not os.path.exists(p):
            sys.exit("no record of " + name)
        with open(p, encoding="utf-8") as f:
            recs.append(json.load(f))
    now = inputs()
    for r in recs:
        if r["inputs"] != now or r["inputs_changed_while_running"]:
            sys.exit("%s ran on other files than those here now" % r["part"])
    out = ["# Run log", "", "**Prototype, provisional configuration.** Synthetic data only. "
           "Written by `tools/run_all.py --log`, which refuses when a part is missing or ran on "
           "other files than the present ones. A pass here is a test result and passes no gate.",
           "", "Run from the folder `07_synthetic_prototype` with Python %s, %s to %s." % (
               recs[0]["python"], min(r["started"] for r in recs),
               max(dt.datetime.fromisoformat(r["started"]) + dt.timedelta(
                   seconds=r["seconds"]) for r in recs)), "", "## Files the runs were made on", "",
           "| Files | SHA-256 over names and contents |", "|---|---|"]
    out += ["| `%s` | `%s` |" % x for x in now.items()]
    out += ["", "The hash of each specification file is in `specs/MANIFEST.json`.", "",
            "## Commands", "", "| Part | What it shows | Command | Exit code | Seconds |",
            "|---|---|---|---|---|"]
    out += ["| %s | %s | `%s` | %d | %d |" % (r["part"], r["shows"], r["command"],
                                             r["exit_code"], r["seconds"]) for r in recs]
    out += ["", "`WORKDIR` is any empty folder outside the project. Exit code 0 means that the "
            "part passed.", "", "## Results", ""]
    for r in recs:
        n, o = PARTS[r["part"]][2], r["output"]
        out += ["**%s**" % r["part"], "", "```"] + (o[-n:] if n > 0 else o[:-n]) + ["```", ""]
    with open(os.path.join(ROOT, "reports", "causality_engine.json"), encoding="utf-8") as f:
        c = json.load(f)
    out += ["## Not run", "", "| Test | Reason |", "|---|---|"]
    out += ["| %s | %s |" % (k, v[:1].upper() + v[1:]) for k, v in c["not_run"].items()]
    out += ["| Expected output of fixture A-Q1 | VAL gives no output that can be written: it rests "
            "on quotes, and `EQ` is not built |",
            "| Tests of the 34 report outputs in sections 2 and 3 of `REPORTING_REQUIREMENTS.md` | "
            "The outputs do not exist |",
            "| Every test on real data | Not authorised |"]
    out += ["", "## What the counts mean", "", "- A causality check is one comparison or one "
            "condition tested on one output. It is not a separate test of a strategy.",
            "- Ledger rows that a check looks through are counted apart, in the `counts` field of "
            "`causality_engine.json`. They are not in the number of checks.",
            "- The comparison runs use random synthetic prices. Their figures mean nothing.",
            "- Two programs that agree can share an error of understanding."]
    with open(os.path.join(ROOT, "reports", "RUN_LOG.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    with open(os.path.join(ROOT, "reports", "planted_faults.txt"), "w", encoding="utf-8") as f:
        f.write("Prototype, provisional configuration. Written by tools/run_all.py --log.\n"
                "Each line is a rule broken on purpose, and the checks that noticed.\n")
        for r in recs:
            if r["part"].startswith("faults-"):
                f.write("\n%s\n%s\n" % (r["command"], "\n".join(r["output"])))
    print("reports/RUN_LOG.md: %d parts, %d with a non-zero exit code" % (
        len(recs), sum(r["exit_code"] != 0 for r in recs)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--list"] or not a:
        for k, v in PARTS.items():
            print("%-22s python3 %s" % (k, v[1]))
    elif a == ["--log"]:
        log()
    else:
        sys.exit(max(run(x) for x in a))
