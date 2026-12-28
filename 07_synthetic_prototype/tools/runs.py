"""The run list of the larger synthetic comparison. Prototype, provisional."""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}


def spec(sid):
    with open(os.path.join(ROOT, "specs", sid + ".md"), encoding="utf-8") as f:
        return json.loads(re.search(r"```json\n(.*?)\n```", f.read(), re.S).group(1))


def ids():
    with open(os.path.join(ROOT, "schemas", "spec_config.schema.json"),
              encoding="utf-8") as f:
        return json.load(f)["properties"]["spec_id"]["enum"]


def run_list(data, rnd, every_setting=True):
    """The default run of every file, then one run for each defined alternative."""
    cal = [d for d, _ in data["calendar"]]
    out = []
    for sid in ids():
        c = spec(sid)
        settings = [{}]
        if every_setting:
            settings += [{k: v} for k, s in c["settings"].items()
                         for v in s["defined_alternatives"]]
        levels = c["fixed"].get("entry_levels", [None])
        for i, ov in enumerate(settings):
            ov = dict(ov)
            if ov.get("strict_undefined_action"):
                ov["window_rule"] = "W-strict"
            for level in (levels if i == 0 else [rnd.choice(levels)]):
                first = rnd.choice([0, 14, 16, 20]) if c["strategy"] == "B" else 0
                r = {"spec_id": sid, "overrides": ov, "history_start": cal[0],
                     "first": cal[first], "last": cal[-1], "entry_level": None,
                     "delays": None, "lambda_stop": None, "cost": None, "margin": None}
                if level:
                    r.update(entry_level=level,
                             delays=dict(D, feed=rnd.choice(["1", "0.5", "40"])),
                             cost={"scenario": rnd.choice(["Gross", "Paper cost", "S1",
                                                           "S2"])},
                             margin={"scenario": rnd.choice(list(c["fixed"]["cap_table"]))})
                    if c["strategy"] == "A":
                        r["lambda_stop"] = "1"
                out.append(r)
    return out


def random_overrides(c, rnd):
    """A random value, defined in the file, for every setting that has a choice."""
    return {k: rnd.choice([s["value"]] + s["defined_alternatives"])
            for k, s in c["settings"].items() if s["defined_alternatives"]}


def rare_run_list(data, rnd):
    """Every file with random combinations of its defined settings, costs and delays."""
    cal = [d for d, _ in data["calendar"]]
    out = []
    for sid in ids():
        c = spec(sid)
        for i in range(5):
            ov = {} if i == 0 else random_overrides(c, rnd)
            first = rnd.choice([0, 14, 16, 20]) if c["strategy"] == "B" else 0
            r = {"spec_id": sid, "overrides": ov, "history_start": cal[rnd.choice([0, 0, 2])],
                 "first": cal[max(first, 2)], "last": cal[-1], "entry_level": None,
                 "delays": None, "lambda_stop": None, "cost": None, "margin": None}
            levels = c["fixed"].get("entry_levels")
            if levels:
                x = rnd.choice(["0", "0.0025", "0.005", "0.01", "0.015", "0.02", "0.03"])
                grid = rnd.choice([
                    {"scenario": "Grid", "s_in": x, "s_out": x,
                     "s_stop": rnd.choice(["0", "0.03"]), "c": rnd.choice(["0.0035", "0.005"])},
                    {"scenario": "fixture", "s_in": "0.03", "s_out": "0.005",
                     "s_stop": "0.05", "c": "0.001"}])
                r.update(entry_level=rnd.choice(levels),
                         delays=rnd.choice([D, dict(D, feed="0", wait="57.99"),
                                            dict(D, feed="0.5", tx="58.5"),
                                            dict(D, tx="0", proc="0", feed="0.01")]),
                         cost=rnd.choice([{"scenario": "Gross"}, {"scenario": "S2"}, grid]),
                         margin=rnd.choice([{"scenario": "fixture", "long": "4", "short": "1.7"}]
                                           + [{"scenario": x} for x in c["fixed"]["cap_table"]]))
                if c["strategy"] == "A":
                    r["lambda_stop"] = rnd.choice(["0.2", "1", "75"])
            out.append(r)
    return out
