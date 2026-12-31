#!/usr/bin/env python3
"""Does a program trade what the frozen file says? Prototype, provisional configuration.

    python3 tests/frozen_values.py [--impl engine] [--path DIR] [--workers N] [--out FILE]

IC-94: a program takes each value of the `fixed` block from the file, or stops when the
file says something it does not implement. This test writes copies of each specification
file with ONE value of that block changed, and runs the program on synthetic bars. The
altered copies live in a temporary folder and are nobody's specification.

A change passes when the program stops with an error, refuses the run, or gives another
result than with the file as it is. The same figures under a changed file are a failure.
A setting that is not built, and a key that is missing or unknown, must stop the program:
another result is not enough, because the output would carry the name of an unbuilt rule.
So must a list of entry levels that is not the list the program implements.
A label that stands in two places must stop it too: in use, as an alternative, or under
`not_built`. The file contradicts itself then, also when the program implements the label
and when the second place writes the same name in another way. A `manifest_fields` that does
not belong to the file must stop it as well: only null is null.
The same goes for a `fixed` block that does not hold what a setting stands for, and for a
run that would be refused. An edit that IC-94 allows must run and change nothing, so that no
program refuses too much. With the files as they are, a run that asks for an unbuilt label is
refused.
One value has two uses, the size of a trade and `R_budget`. There each use is asked for
apart, because a changed `R_budget` would hide a size that did not move.
"""
import argparse
import importlib
import json
import multiprocessing as mp
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]
import ic94_cases                               # noqa: E402
import runs                                         # noqa: E402
import synthetic                                    # noqa: E402

# Another number for each number of the block, far enough away to move a result.
NUMBERS = {"A_0": "61000", "risk_fraction": "0.001", "target_R": "2", "tick": "3.00",
           "cap": "0.5", "commission_per_share": "0.9", "slippage_per_share": "0.4",
           "slippage": "0.4", "min_commission_per_order": "900", "max_leverage": "0.3",
           "target_vol": "0.001", "vol_target": "0.001", "window": 9, "vol_returns": 9,
           "vol_divisor": 14, "entry_levels": ["E0"]}
BLOCK = re.compile(r"(```json\n)(.*?)(\n```)", re.S)


def changes():
    """(spec, key, new value): one other number, or for a text value every other value the
    nineteen files use under that key, and one that no file uses."""
    seen = {}
    for sid in runs.ids():
        for k, v in runs.spec(sid)["fixed"].items():
            seen.setdefault(k, []).append(v)
    out = []
    for sid in runs.ids():
        for k, v in runs.spec(sid)["fixed"].items():
            if k in NUMBERS:
                out.append((sid, k, NUMBERS[k]))
                continue
            other = [x for i, x in enumerate(seen[k]) if x != v and x not in seen[k][:i]]
            out += [(sid, k, x) for x in other + ["no file says this"]]
    return out


def edits(spec):
    """(what, key, value) for each edit that must STOP the program. `spec` is changed by
    calling the last item."""
    out = []
    for block in ("fixed", "settings"):
        for k in spec[block]:
            out.append(("missing key", block + "." + k, None, lambda x, b=block, k=k: x[b].pop(k)))
        out.append(("unknown key", block, None, lambda x, b=block: x[b].update(
            no_such_key=dict(value="x", defined_alternatives=[]) if b == "settings" else "x")))
    if spec["family"] == "exec":
        for what, x, ok in ic94_cases.levels(spec):
            if not ok:
                out.append(("entry levels not built, " + what, "fixed.entry_levels", x,
                            lambda s, x=x: s["fixed"].update(entry_levels=x)))
    for k, v in spec["settings"].items():
        for new in v.get("not_built", []) + ["no file says this"]:
            out.append(("value not built", "settings." + k, new,
                        lambda x, k=k, n=new: x["settings"][k].update(value=n)))
            out.append(("alternative not built", "settings." + k, new, lambda x, k=k, n=new:
                        x["settings"][k]["defined_alternatives"].append(n)))
    for k, v in (spec["manifest_fields"] or {}).items() if spec["family"] == "exec" else ():
        field = "values" if k == "margin_scenarios" else "scenarios"
        out.append(("missing key", "manifest_fields." + k, None,
                    lambda x, k=k: x["manifest_fields"].pop(k)))
        for new in v["not_built"] + ["no file says this"]:
            out.append(("scenario not built", "manifest_fields." + k, new,
                        lambda x, k=k, f=field, n=new: x["manifest_fields"][k][f].append(n)))
            if "cap_table" in v:
                def add(x, k=k, n=new):
                    x["manifest_fields"][k]["values"].append(n)
                    x["manifest_fields"][k]["cap_table"][n] = ["1.00", "1.00"]
                out.append(("scenario not built", "manifest_fields." + k + " and its caps", new,
                            add))
            else:
                out.append(("value not built", "manifest_fields." + k, new, lambda x, k=k, n=new:
                            x["manifest_fields"][k].update(value=n)))
    return out


def contradictions(spec):
    """(what, key, label, change) for each label listed in a second place, for each unbuilt
    label in use, for each key inside an entry, and for each setting `fixed` follows."""
    out = []

    def add(what, key, label, f):
        out.append((what, key, label, f))
    for block in ("settings", "manifest_fields"):
        for k, v in (spec[block] or {}).items():
            where = block + "." + k
            get = lambda x, b=block, k=k: x[b][k]
            lists = [f for f in ("values", "scenarios") if f in v]
            use = ([v["value"]] if "value" in v else []) + [x for f in lists for x in v[f]]
            for x in use:
                add("in use and not built", where, x,
                    lambda s, g=get, x=x: g(s)["not_built"].append(x))
                add("in use and an alternative", where, x,
                    lambda s, g=get, x=x: g(s)["defined_alternatives"].append(x))
            for x in v["defined_alternatives"]:
                add("an alternative and not built", where, x,
                    lambda s, g=get, x=x: g(s)["not_built"].append(x))
                for f in lists:
                    add("an alternative and in use", where + "." + f, x,
                        lambda s, g=get, f=f, x=x: g(s)[f].append(x))
            for x in use + v["defined_alternatives"]:   # the same name, written otherwise
                for how, y, same in ic94_cases.names(x):
                    if same and y != x:
                        add("in use or an alternative, and not built by its name, " + how,
                            where, y, lambda s, g=get, y=y: g(s)["not_built"].append(y))
            for key in v:                               # the keys inside the entry
                if key != "note":
                    add("missing inner key", where, key, lambda s, g=get, y=key: g(s).pop(y))
            add("unknown inner key", where, "no_such_key",
                lambda s, g=get: g(s).update(no_such_key="x"))
            for f in lists + ["defined_alternatives", "not_built"]:
                add("no list of names", where + "." + f, "a text",
                    lambda s, g=get, f=f: g(s).update({f: "x"}))
                add("no list of names", where + "." + f, 7,
                    lambda s, g=get, f=f: g(s)[f].append(7))
    for how, x, ok in ic94_cases.blocks(spec, spec["manifest_fields"] or an_exec_block()):
        if not ok:
            add("no block of this file", "manifest_fields", how, form_of_block(how, x))
    if "signal_reading" in spec["settings"]:
        now = spec["settings"]["signal_reading"]["value"]
        other = json.loads(BLOCK.search(open(os.path.join(ROOT, "specs", spec["spec_id"].replace(
            "." + now, "." + {"text": "code", "code": "text"}[now]) + ".md"),
            encoding="utf-8").read()).group(2))
        x = other["settings"]["signal_reading"]["value"]
        add("not what the setting stands for", "settings.signal_reading", x,
            lambda s: s["settings"]["signal_reading"].update(value=x))
        for k in ("position_rule", "previous_close"):
            add("not what the setting stands for", "fixed." + k, other["fixed"][k],
                lambda s, k=k: s["fixed"].update({k: other["fixed"][k]}))
    if "vol_window_rule" in spec["settings"]:
        for k, n in (("vol_returns", 15), ("vol_divisor", 14)):
            add("not what the setting stands for", "fixed." + k, n,
                lambda s, k=k, n=n: s["fixed"].update({k: n}))
    return out


def an_exec_block():
    return runs.spec("A1-exec")["manifest_fields"]


def form_of_block(how, x):
    def change(s):
        s["manifest_fields"] = x
        if how == ic94_cases.MISSING:
            del s["manifest_fields"]
    return change


def harmless(spec):
    """(what, key, change) for each edit that IC-94 allows and that changes no figure."""
    for k, v in spec["settings"].items():
        yield "a note added or left out", "settings." + k, lambda s, k=k: (
            s["settings"][k].pop("note") if "note" in s["settings"][k] else
            s["settings"][k].update(note="x"))
        for f in ("defined_alternatives", "not_built"):
            if v[f]:
                yield "a label twice in one list", "settings.%s.%s" % (k, f), (
                    lambda s, k=k, f=f, x=v[f][0]: s["settings"][k][f].append(x))
    for block in ("settings", "manifest_fields"):
        for k, v in (spec[block] or {}).items():
            for x in [v[f] for f in ("value",) if f in v] + v.get("values", []) + \
                    v.get("scenarios", []) + v["defined_alternatives"]:
                for how, y, same in ic94_cases.names(x):
                    if not same:
                        yield "another name under not_built, " + how, "%s.%s, %s" % (
                            block, k, y), (lambda s, b=block, k=k, y=y:
                                           s[b][k]["not_built"].append(y))
    for how, x, ok in ic94_cases.blocks(spec, spec["manifest_fields"] or an_exec_block()):
        if ok:
            yield "the block of this file", "manifest_fields, " + how, form_of_block(how, x)
    for k, x in (("spec_id", "B0-paper"), ("strategy", "B"), ("strategy", "A"), ("family", "exec"),
                 ("family", "nb"), ("instrument", "SPY"), ("run_class", "sensitivity"),
                 ("fixed_follows_setting", {}), ("register", {})):
        yield "a key beside the three blocks", "%s, %s" % (k, x), (
            lambda s, k=k, x=x: s.update({k: x}))
    if spec["family"] == "exec":
        def move(k, a, b, i):
            return lambda s: s["manifest_fields"][k][b].append(s["manifest_fields"][k][a].pop(i))
        yield ("a scenario in the other list", "manifest_fields.margin_scenarios",
               move("margin_scenarios", "values", "defined_alternatives", -1))
        yield ("a scenario in the other list", "manifest_fields.cost_model",
               move("cost_model", "scenarios", "defined_alternatives",
                    spec["manifest_fields"]["cost_model"]["scenarios"].index("S1")))
        yield ("a scenario in the other list", "manifest_fields.cost_model, Grid",
               move("cost_model", "defined_alternatives", "scenarios", 0))


def unbuilt_runs(spec, r):
    """(field, label, the run that asks for it, the reason it must be refused with)."""
    for k, v in spec["settings"].items():
        for x in v["not_built"]:
            yield "settings." + k, x, dict(r, overrides={k: x}), "setting_not_defined"
    if spec["family"] == "exec":
        for field, k in (("margin", "margin_scenarios"), ("cost", "cost_model")):
            for x in spec["manifest_fields"][k]["not_built"]:
                yield ("manifest_fields." + k, x, dict(r, **{field: {"scenario": x}}),
                       field + "_not_defined")


def figures(impl, folder, sid, jobs):
    """Results under the specification files of `folder`, or the error that stopped it."""
    os.environ["SPECS_DIR"] = folder
    for m in [m for m in sys.modules if m == impl or m.startswith(impl + ".")]:
        del sys.modules[m]                              # no file read earlier is kept
    run = importlib.import_module(impl).run
    out = []
    for data, r, t in jobs:
        try:
            o = run(data, r, test_inputs=t)
        except Exception as e:
            return "stopped: %s" % type(e).__name__
        if o["status"] == "refused":
            return "refused: %s" % o["refusal"]
        out.append(json.dumps([o[k] for k in ("sessions", "trades", "decisions", "orders",
                                              "cell")], sort_keys=True))
    return out


def unused(key, new, base, got):
    """For the value with two uses: the use that did not follow the file, or None."""
    if key != "risk_fraction":
        return None
    old, now = [json.loads(x) for x in base], [json.loads(x) for x in got]
    if [t["shares"] for x in old for t in x[1]] == [t["shares"] for x in now for t in x[1]]:
        return "SAME SIZES"
    for sessions, trades in (x[:2] for x in now):
        A = {s["date"]: s["A"] for s in sessions}
        for t in trades:
            if t.get("R_budget") is not None:
                unit = float(A[t["date"]]) * float(new)
                if abs(float(t["R_budget"]) * unit - float(t["net"])) > 1e-6 * max(
                        1, abs(float(t["net"]))):
                    return "R_budget NOT FROM THE FILE"
    return None


def target_days():
    """Entry 100.00, stop 99.00, so a target at 10R is 110.00. The day's high is that
    level, half a cent beyond it or one cent beyond it: the target tests part here."""
    days, bars = synthetic.calendar("2099-01-05", 22), []
    highs = ("100.00", "110.00", "110.005", "110.01", "111.00") * 5
    for (d, close), high in zip(days, highs):
        for m in range(570, 960):
            o, h, l, c = ("100.00",) * 4
            if m < 575:
                l, c = "99.00" if m == 570 else o, "99.90" if m == 570 else o
                o = "99.80" if m == 570 else o
            elif m == 600:
                h = high
            bars.append([d, "%02d:%02d" % divmod(m, 60), o, h, l, c, 1000])
    return {"calendar": days, "primary": bars, "second": None, "gaps": [], "halts": [],
            "dividends": [], "ssr": []}


def jobs_for(sid):
    """A few default runs. A strict target test needs a target, so A-nb2025 gets one."""
    import random
    out = []
    sets = [synthetic.dataset(3), synthetic.dataset(5), synthetic.rare_dataset(201)]
    if sid[0] == "A":
        sets.append(target_days())
    for data in sets:
        for r, t in runs.run_list(data, random.Random(3), every_setting=False):
            if r["spec_id"] == sid:
                if r["margin"]:
                    r = dict(r, margin={"scenario": "M-maint-ref"}, cost={"scenario": "S1"})
                out.append((data, r, t))
                if sid == "A-nb2025":
                    out.append((data, r, {"target_R": "2"}))
    return out


def one(a):
    impl, path, sid = a
    if path and path not in sys.path:
        sys.path.insert(0, path)
    specs, jobs, res = os.path.join(ROOT, "specs"), jobs_for(sid), []
    base = figures(impl, specs, sid, jobs)
    if isinstance(base, str):
        return [(sid, "(the file as it is)", None, base, False)]
    with open(os.path.join(specs, sid + ".md"), encoding="utf-8") as f:
        text = f.read()
    todo = [(key, new, False, lambda x, k=key, n=new: x["fixed"].update({k: n}))
            for s, key, new in changes() if s == sid]
    spec = json.loads(BLOCK.search(text).group(2))
    todo += [(what + ": " + key, new, True, change)
             for what, key, new, change in edits(spec) + contradictions(spec)]
    todo += [(what + ": " + key, None, "same", change) for what, key, change in harmless(spec)]
    data, r = jobs[0][:2]
    refused = [(data, dict(r, overrides={"no_such_setting": "x"}), None)]
    grid = [(data, dict(r, cost={"scenario": "Grid", "s_in": "0.01", "s_out": "0.01",
                                 "s_stop": "0.03", "c": "0.0035"}), None)]
    n = 0
    for what, key, new, change in contradictions(spec):
        if " and " in what or what.startswith(("not what", "no block")):
            todo.append(("under a refused run, " + what + ": " + key, new, "refused", change))
            n += 1
    got = figures(impl, specs, sid, refused)            # the control: no contradiction
    if n:
        res.append((sid, "a run refused under the file as it is", None, got,
                    got == "refused: setting_not_defined"))
    for key, label, run, why in unbuilt_runs(spec, r):
        got = figures(impl, specs, sid, [(data, run, None)])
        res.append((sid, "a run asks for an unbuilt label: " + key, label, got if isinstance(
            got, str) else "NOT REFUSED", got == "refused: " + why))
    for key, new, must_stop, change in todo:
        with tempfile.TemporaryDirectory() as tmp:
            for n in os.listdir(specs):                 # the other files are unchanged
                if n != sid + ".md":
                    os.symlink(os.path.join(specs, n), os.path.join(tmp, n))
            spec = json.loads(BLOCK.search(text).group(2))
            change(spec)
            with open(os.path.join(tmp, sid + ".md"), "w", encoding="utf-8") as f:
                f.write(BLOCK.sub(lambda m: m.group(1) + json.dumps(
                    spec, ensure_ascii=False, indent=1) + m.group(3), text, count=1))
            ask = grid if key.endswith("Grid") and must_stop == "same" else jobs[:1]
            got = figures(impl, tmp, sid, refused if must_stop == "refused" else ask
                          if must_stop == "same" else
                          jobs[:1] if must_stop else jobs)
        if must_stop == "same":
            want = figures(impl, specs, sid, ask) if ask is grid else base[:1]
            how = "allowed, and the same result" if got == want else str(got)[:60]
            res.append((sid, key, new, how, got == want and not isinstance(got, str)))
            continue
        bad = None if isinstance(got, str) else "SAME RESULT" if got == base else \
            unused(key, new, base, got)
        if must_stop and not (isinstance(got, str) and got.startswith("stopped")):
            bad = "DID NOT STOP"
        how = bad or (got if isinstance(got, str) else "another result")
        res.append((sid, key, new, how, bad is None))
    return res


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--impl", default="engine")
    a.add_argument("--path")
    a.add_argument("--out")
    a.add_argument("--workers", type=int, default=6)
    a.add_argument("--show", type=int, default=40)
    a.add_argument("--until-fail", action="store_true",
                   help="stop at the first file with a failure: for planted faults only")
    a = a.parse_args()
    with mp.get_context("spawn").Pool(a.workers) as pool:
        res = []
        for r in pool.imap_unordered(one, [(a.impl, a.path, s) for s in runs.ids()], chunksize=1):
            res += r
            if a.until_fail and not all(x[4] for x in r):
                break                                   # leaving the block ends the pool
    res.sort(key=lambda x: (x[0], x[1], str(x[2])))
    bad = [x for x in res if not x[4]]
    kinds = {}
    for x in res:
        k = x[3].split(":")[0]
        kinds[k] = kinds.get(k, 0) + 1
    print("%s: %d changed values in %d files, %d ignored" % (
        a.impl, len(res), len({x[0] for x in res}), len(bad)))
    for k, n in sorted(kinds.items()):
        print("  %-20s %d" % (k, n))
    if bad:
        print("  FAIL %d %s" % (len(bad), " ".join(sorted({x[0] + ":" + x[1] for x in bad}))))
    for x in bad[:a.show]:
        print("    %s: %s -> %r (%s)" % x[:4])
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f:
            json.dump({"label": "prototype, provisional configuration; synthetic",
                       "implementation": a.impl, "changed_values": len(res),
                       "ignored": len(bad), "how": kinds,
                       "rows": [dict(zip(("spec", "key", "value", "outcome"), x[:4]))
                                for x in res]}, f, indent=1, ensure_ascii=False)
            f.write("\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
