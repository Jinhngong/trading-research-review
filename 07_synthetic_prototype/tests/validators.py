#!/usr/bin/env python3
"""Do the validators agree on the cases of IC-94? Prototype, provisional configuration.

    python3 tests/validators.py

Three questions, asked of every specification file: which forms of `manifest_fields` are
accepted, which labels have one name, and, of the -exec files, which lists of entry levels
are accepted. The cases are those of tools/ic94_cases.py. Each goes to the primary engine and
to the independent program. The first two kinds go to tools/check_states.py as well, and the
forms of `manifest_fields` to the schema alone too. All must give the verdict that IC-94
gives. A program must refuse with the error it has for this: a crash is a failure.

This calls the validators and runs nothing. tests/frozen_values.py puts the same cases into
specification files and runs the programs on them.
"""
import copy
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]
import check_states                             # noqa: E402
import ic94_cases                               # noqa: E402
import runs                                     # noqa: E402
from engine import config                       # noqa: E402
from independent import frozen                  # noqa: E402
from jsonschema_mini import check               # noqa: E402


def program(validate, error):
    def ask(spec):
        try:
            validate(copy.deepcopy(spec))
        except error:
            return "refuses"
        except Exception as e:                  # noqa: BLE001
            return "crashes: %r" % e
        return "accepts"
    return ask


def main():
    with open(os.path.join(ROOT, "schemas", "spec_config.schema.json"), encoding="utf-8") as f:
        schema = json.load(f)
    with open(os.path.join(ROOT, "CONFIGURATION_REGISTER.md"), encoding="utf-8") as f:
        rows = {int(n): t for n, t in re.findall(r"^\| (\d+) \| (.*)$", f.read(), re.M)}

    def finds(problems):
        def ask(spec):
            try:
                return "refuses" if problems(spec) else "accepts"
            except Exception as e:              # noqa: BLE001
                return "crashes: %r" % e
        return ask
    ask = {"engine": program(config.check_fixed, config.NotBuiltFor),
           "independent": program(frozen.check_blocks, frozen.SpecError)}
    specs = {sid: runs.spec(sid) for sid in runs.ids()}
    count, bad = {}, []

    def case(kind, sid, what, spec, right, others):
        got = {k: f(spec) for k, f in ask.items()}
        got.update((k, f(spec)) for k, f in others.items())
        n = count.setdefault((kind, right), [0, 0])
        n[0] += 1
        if set(got.values()) == {right}:
            n[1] += 1
        else:
            bad.append("%s, %s: must be %s, got %s" % (sid, what, right, got))

    for sid, c in specs.items():
        for what, x, ok in ic94_cases.blocks(c, c["manifest_fields"] or
                                             specs["A1-exec"]["manifest_fields"]):
            case("forms of manifest_fields", sid, "manifest_fields: " + what,
                 ic94_cases.put(c, what, x), "accepts" if ok else "refuses", {
                     "schema": finds(lambda s: check(s, schema)),
                     "state checker": finds(
                         lambda s: check_states.problems(sid, s, schema, rows))})
        for what, x, ok in ic94_cases.levels(c) if c["family"] == "exec" else ():
            case("lists of entry levels", sid, "entry_levels: " + what,
                 dict(c, fixed=dict(c["fixed"], entry_levels=x)),
                 "accepts" if ok else "refuses", {})
        for block in ("settings", "manifest_fields"):
            for k, v in (c[block] or {}).items():
                for label in [v[x] for x in ("value",) if x in v] + v.get("values", []) + \
                        v.get("scenarios", []) + v["defined_alternatives"]:
                    for what, x, same in ic94_cases.names(label):
                        s = copy.deepcopy(c)
                        s[block][k]["not_built"].append(x)
                        # Of the checker only the test of IC-94 counts here: it also tests
                        # the state labels, which no program reads.
                        case("labels under not_built", sid, "%s: %r beside %r (%s)" % (
                            k, x, label, what), s, "refuses" if same else "accepts", {
                                "state checker": finds(lambda s: check_states.contradictions(
                                    k, s[block][k]))})
    for x in bad[:20]:
        print("DISAGREE  " + x)
    for (kind, right), (n, ok) in count.items():
        print("%s: %d that IC-94 %s, %d with that verdict from all" % (kind, n, right, ok))
    print("%d cases in %d files, %d without agreement" % (
        sum(n for n, _ in count.values()), len(specs), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
