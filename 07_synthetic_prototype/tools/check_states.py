#!/usr/bin/env python3
"""Every state label in every configuration file is one of the four, nothing open is left
without one (CONFIGURATION_REGISTER section 2), no label has two states at once, and
`manifest_fields` is an object in the -exec files and null in the others (IC-94).
Prototype, provisional configuration.

    python3 tools/check_states.py

It reads the configuration blocks, the schema and the register. It runs no program and
holds no trading rule. The last lines plant wrong labels and contradictory declarations in
a copy and must catch each. What IC-94 allows is planted too and must pass.
"""
import copy
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ic94_cases                               # noqa: E402
import runs                                     # noqa: E402
from jsonschema_mini import check               # noqa: E402

FOUR = ("PROVISIONAL DEFAULT", "DEFINED ALTERNATIVE — UNREGISTERED", "NOT BUILT", "SETTLED")
STATE_KEYS = ("state", "alternatives_state", "fixed_state")
# the register row of every setting that a specification file can carry
ROW = {"signal_reading": 1, "window_rule": 2, "vol_window_rule": 3,
       "strict_undefined_action": 4, "equity_rule": 5, "code_file_other_output": 6,
       "opening_gap_record": 7, "pc_rule": 8, "paper_gap_rule": 9, "lifetime_rule": 10,
       "notrade_record": 11, "margin_scenarios": 14, "cost_model": 15}
SOURCE_FACTS = {"target_R"}                     # SETTLED, in no register row


def labels(x, path=""):
    """Every state label in a configuration, with its place."""
    if isinstance(x, dict):
        for k, v in x.items():
            if k in STATE_KEYS:
                yield path + "." + k, v
            else:
                yield from labels(v, path + "." + k)
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from labels(v, "%s[%d]" % (path, i))


def name_of(label):
    """IC-94: the text before the first comma, without the white space around it; names are
    compared without regard to case."""
    return str(label).split(",")[0].strip().casefold()


def contradictions(w, v):
    """IC-94: inside one setting or manifest field a label is in use, or a defined
    alternative, or not built. Never two of the three."""
    use = [v[k] for k in ("value",) if k in v] + v.get("values", []) + v.get("scenarios", [])
    held = {"in use": use, "a defined alternative": v["defined_alternatives"],
            "not built": v["not_built"]}
    held = [(k, {name_of(x) for x in xs}) for k, xs in held.items()]
    return ["%s: %r is %s and also %s" % (w, x, a, b) for i, (a, p) in enumerate(held)
            for b, q in held[i + 1:] for x in sorted(p & q)]


def problems(sid, c, schema, rows):
    out = ["%s: %s" % (sid, e) for e in check(c, schema)]
    for p, v in labels(c):
        if v not in FOUR and not (v is None and p.endswith("alternatives_state")):
            out.append("%s%s: %r is not one of the four states" % (sid, p, v))
    if c.get("fixed_state") != "SETTLED":
        out.append("%s: `fixed` has no state" % sid)
    for k, s in c["fixed_follows_setting"].items():
        if k not in c["fixed"] or s not in c["settings"]:
            out.append("%s: fixed_follows_setting names %s, %s" % (sid, k, s))
    fields = c.get("manifest_fields")                 # its form is tested by the schema
    fields = fields if isinstance(fields, dict) else {}
    for k, v in list(c["settings"].items()) + list(fields.items()):
        w = "%s.%s" % (sid, k)
        out += contradictions(w, v)
        if (v["alternatives_state"] is None) != (not v["defined_alternatives"]):
            out.append(w + ": alternatives and their label do not agree")
        if v["state"] == "SETTLED" and (v["defined_alternatives"] or v["not_built"]):
            out.append(w + ": a settled entry has alternatives")
        if (v["state"] == "PROVISIONAL DEFAULT") != bool(v["decision"]):
            out.append(w + ": a provisional default names its decision, and nothing else does")
        if k in ROW:
            for a in [v.get("value")] + v["defined_alternatives"]:
                name = str(a).split(",")[0]
                if k not in ("signal_reading", "code_file_other_output") and a and \
                        name.lower() not in rows[ROW[k]].lower():
                    out.append("%s: %s is not in row %d of the register" % (w, a, ROW[k]))
        elif k not in SOURCE_FACTS:
            out.append(w + ": in no row of the register")
    text = json.dumps(c, ensure_ascii=False).lower()
    if "fixture" in text:
        out.append("%s: the configuration block names a fixture" % sid)
    if c["family"] == "exec" and "m-paper" in text:
        out.append("%s: an -exec file names M-paper" % sid)
    return out


def main():
    with open(os.path.join(ROOT, "schemas", "spec_config.schema.json"), encoding="utf-8") as f:
        schema = json.load(f)
    with open(os.path.join(ROOT, "CONFIGURATION_REGISTER.md"), encoding="utf-8") as f:
        reg = f.read()
    rows = {int(n): t for n, t in re.findall(r"^\| (\d+) \| (.*)$", reg, re.M)}
    bad, counts = [], {}
    if len(rows) != 15:
        bad.append("the register has %d rows, not 15" % len(rows))
    alt = rows[14].split("|")[4]
    if "M-paper" in alt:
        bad.append("register row 14 lists M-paper as a defined alternative")
    for m in re.findall(r'"(fixture only[^"]*)"', json.dumps(schema)):
        bad.append("the schema allows the label %r" % m)
    specs = {sid: runs.spec(sid) for sid in runs.ids()}
    for sid, c in specs.items():
        bad += problems(sid, c, schema, rows)
        for _, v in labels(c):
            if v:
                counts[v] = counts.get(v, 0) + 1
    # planted: each must be caught
    def plant(sid, f):
        c = copy.deepcopy(specs[sid])
        f(c)
        return bool(problems(sid, c, schema, rows))
    planted = {
        "the label 'fixture only (IC-06)'": plant("A-nb2025", lambda c: c["settings"][
            "target_R"].update(defined_alternatives=["10"],
                               alternatives_state="fixture only (IC-06)")),
        "a target alternative with a legal label": plant("A-nb2025", lambda c: c["settings"][
            "target_R"].update(defined_alternatives=["10"], alternatives_state=FOUR[1])),
        "an open setting called SETTLED": plant("A1-exec", lambda c: c["settings"][
            "lifetime_rule"].update(state="SETTLED")),
        "M-paper offered to an -exec file": plant("A1-exec", lambda c: c["manifest_fields"][
            "margin_scenarios"].update(defined_alternatives=["M-paper"],
                                       alternatives_state=FOUR[1])),
        "a setting that is in no register row": plant("B1-paper", lambda c: c[
            "settings"].update(new=dict(c["settings"]["pc_rule"]))),
        "a fixed block without a state": plant("B1-paper", lambda c: c.pop("fixed_state"))}
    wrong = len(planted)
    # planted: in every file, each label listed in a second place. The state labels stay
    # legal and agree with the lists, so that only the test of IC-94 can catch it.
    def second_place(sid, block, k, label, to):
        c = copy.deepcopy(specs[sid])
        v = c[block][k]
        v[to].append(label)
        if to == "defined_alternatives":
            v["alternatives_state"] = FOUR[1]
        return any(" and also " in x for x in problems(sid, c, schema, rows))
    kinds = {}
    for sid, c in specs.items():
        for block in ("settings", "manifest_fields"):
            for k, v in (c[block] or {}).items():
                use = [v[x] for x in ("value",) if x in v] + v.get("values", []) + \
                    v.get("scenarios", [])
                todo = [(x, to) for x in use for to in ("defined_alternatives", "not_built")]
                todo += [(x, "not_built") for x in v["defined_alternatives"]]
                todo += [(x, "defined_alternatives") for x in v["not_built"]]
                todo += [(x, to) for x in v["not_built"] for to in ("values", "scenarios")
                         if to in v]
                for label, to in todo:
                    caught = second_place(sid, block, k, label, to)
                    planted["%s.%s: %s also under %s" % (sid, k, label, to)] = caught
                    kind = k if block == "manifest_fields" else "settings"
                    kinds.setdefault(kind, []).append(caught)
        for k, v in c["settings"].items():              # an unbuilt label as the value
            for x in v["not_built"]:
                caught = any(" and also " in y for y in problems(sid, dict(c, settings=dict(
                    c["settings"], **{k: dict(v, value=x)})), schema, rows))
                planted["%s.%s: the value is %s, not built" % (sid, k, x)] = caught
                kinds["settings"].append(caught)
    # planted: one name written in other ways, and names that only look alike
    ways = {True: [], False: []}
    for sid, c in specs.items():
        for block in ("settings", "manifest_fields"):
            for k, v in (c[block] or {}).items():
                for label in [v[x] for x in ("value",) if x in v] + v.get("values", []) + \
                        v.get("scenarios", []) + v["defined_alternatives"]:
                    for how, x, same in ic94_cases.names(label):
                        right = second_place(sid, block, k, x, "not_built") == same
                        planted["%s.%s: %r beside %r" % (sid, k, x, label)] = right
                        ways[same].append(right)
    # planted: `manifest_fields` of every form
    forms = {True: [], False: []}
    for sid, c in specs.items():
        for what, x, allowed in ic94_cases.blocks(c, specs["A1-exec"]["manifest_fields"]):
            new = ic94_cases.put(c, what, x)
            right = (not check(new, schema)) == (not problems(sid, new, schema, rows)) == allowed
            planted["%s.manifest_fields: %s" % (sid, what)] = right
            forms[allowed].append(right)
    for k, caught in planted.items():
        if not caught:
            bad.append("wrong verdict when planted: " + k)
    for x in bad:
        print("PROBLEM  " + x)
    print("%d specification files, %d state labels: %s" % (len(specs), sum(counts.values()),
          "; ".join("%d %s" % (n, k) for k, n in sorted(counts.items()))))
    print("%d contradictions planted, %d caught: %s" % (
        sum(map(len, kinds.values())), sum(map(sum, kinds.values())), "; ".join(
            "%s %d of %d" % (k, sum(x), len(x)) for k, x in sorted(kinds.items()))))
    print("%d labels under one name planted, %d caught; %d near names, %d let through; %d wrong "
          "manifest_fields, %d caught; %d right ones, %d let through" % tuple(
              f(x) for x in (ways[True], ways[False], forms[False], forms[True])
              for f in (len, sum)))
    print("%d wrong labels planted, %d caught; %d problems" % (
        wrong, sum(list(planted.values())[:wrong]), len(bad)))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
