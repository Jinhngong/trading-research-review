"""Specification files, settings and refusals (schemas/INTERFACE.md section 2)."""
import hashlib
import json
import os
import re
from fractions import Fraction

from .common import dec

SPECS = os.environ.get("SPECS_DIR") or os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "specs")
SPEC_IDS = """A1-paper.touch A1-paper.through A2-paper.touch A2-paper.through
A-nb2025 A-nb2026 A1-exec A2-exec B0-paper B1-paper B2-paper B1-code-py
B1-code-matlab B2-code-py B2-code-matlab B1-exec.text B1-exec.code B2-exec.text
B2-exec.code""".split()
RUN_FIELDS = {"spec_id", "overrides", "history_start", "first", "last",
              "entry_level", "delays", "lambda_stop", "cost", "margin"}
CENT = Fraction(1, 100)
GRID = {Fraction(x) for x in ("0", "0.0025", "0.005", "0.01", "0.015", "0.02", "0.03")}
_cache = {}


class Refused(Exception):
    pass


class NotBuiltFor(ValueError):
    """The specification file holds a value this program does not implement (IC-94)."""


# Values the program takes from the file, and the values it is written for where it does not.
# Nothing in the `fixed` block may be passed over in silence.
READ = {"A_0", "risk_fraction", "target_R", "tick", "cap", "commission_per_share",
        "slippage_per_share", "min_commission_per_order", "max_leverage", "target_vol",
        "vol_target"}
CLOSES = "less the cash dividend on the ex-dividend date"
BUILT = {"window": (14,), "vol_returns": (14,), "vol_divisor": (13,), "slippage": ("0",),
         "entry_bar": ("09:35",), "exit_scan_from": ("09:35",),
         "fill": ("close of the decision bar",), "level_of_record": ("E1",),
         "stop_exit_of_record": ("SX-next",), "arithmetic": ("IEEE double, coded order",),
         "bars_after_early_close": ("kept", "removed"), "previous_close": ("raw", CLOSES),
         "position_rule": ("B0", "B1-paper", "B1-code"), "listing": ("Python", "MATLAB"),
         "sizing_type": ("full_notional", "vol_target")}
BY_LISTING = {
    "Python": {"skip_test": "every sigma_open of the day is missing", "rounding":
               "half to even", "volatility":
               "14 returns, days k-15 to k-2 of the file, divisor 13"},
    "MATLAB": {"skip_test": "the first sigma_open of the day is missing", "rounding":
               "half away from zero", "volatility":
               "15 returns, days k-15 to k-1 of the file, divisor 14"}}


LEVELS = {"A": ["E0", "E1", "E2"], "B": ["E0", "E1"]}     # of the -exec files (SPEC 2.2, 4.6)


# What it implements of the settings and the manifest fields (IC-94), and the keys each kind
# of file must have. A label under `not_built` is in neither.
SETTINGS = {"equity_rule": ("compound", "fre"), "opening_gap_record": ("by_cause", "unpriced_any"),
            "lifetime_rule": ("F-AX3", "SG-reopen", "SG-nextbar"),
            "notrade_record": ("zero_no_fill", "unpriced", "nextbar_fill"),
            "paper_gap_rule": ("as_exec",), "pc_rule": ("carry_verified", "strict"),
            "window_rule": ("W-substitute", "W-strict"),
            "strict_undefined_action": ("exit", "hold"),
            "vol_window_rule": ("V-consecutive",), "code_file_other_output": ("off",),
            "signal_reading": ("text", "code"), "target_R": ("10", "inf")}
MANIFEST = {"margin_scenarios": {"M-1x", "M-maint-ref"},
            "cost_model": {"Gross", "Paper cost", "S1", "S2", "Grid, at the levels of VAL §5"}}
A_KEYS = "A_0 risk_fraction target_test "
B_KEYS = "A_0 window position_rule previous_close sizing "
KEYS = {"A-exec": A_KEYS + "target_R tick entry_levels level_of_record stop_exit_of_record",
        "A-paper": A_KEYS + "target_R cap commission_per_share slippage entry_bar exit_scan_from",
        "A-nb": A_KEYS + "cap commission_per_share arithmetic bars_after_early_close",
        "B-exec": B_KEYS + "entry_levels level_of_record",
        "B-paper": B_KEYS + "commission_per_share slippage_per_share fill",
        "B-code": "A_0 arithmetic commission_per_share min_commission_per_order listing "
                  "max_leverage position_rule rounding sizing_type skip_test target_vol "
                  "volatility"}
COMMON = "equity_rule opening_gap_record lifetime_rule notrade_record "
B_SETTINGS = COMMON + "pc_rule window_rule strict_undefined_action "
SETTING_KEYS = {"A-exec": COMMON, "A-paper": COMMON + "paper_gap_rule", "A-nb": "target_R",
                "B-exec": B_SETTINGS + "signal_reading", "B-paper": B_SETTINGS + "paper_gap_rule",
                "B-code": "code_file_other_output"}


# The keys inside a setting and inside each manifest field; `note` may be left out.
ENTRY = {"state", "decision", "defined_alternatives", "alternatives_state", "not_built"}
INSIDE = {"settings": ENTRY | {"value", "defined_in"},
          "margin_scenarios": ENTRY | {"values", "cap_table"},
          "cost_model": ENTRY | {"value", "scenarios"}}
# What the name of a setting stands for in the `fixed` block (SPEC 4.6, 4.9).
STANDS_FOR = {("signal_reading", "text"): {"position_rule": "B1-paper", "previous_close": "raw"},
              ("signal_reading", "code"): {"position_rule": "B1-code", "previous_close": CLOSES},
              ("vol_window_rule", "V-consecutive"): {"vol_returns": 14, "vol_divisor": 13}}


def name_of(label):
    """IC-94: the text before the first comma, without the white space around it; names are
    compared without regard to case."""
    return label.split(",")[0].strip().casefold()


def one_state(where, entry, keys):
    """IC-94: the entry has its keys, and a label stands in one place only: in use, as an
    alternative, or under `not_built`."""
    if not isinstance(entry, dict) or set(entry) - {"note"} != keys:
        raise NotBuiltFor("%s: missing or unknown keys" % where)
    place = {}
    for part in ("value", "values", "scenarios", "defined_alternatives", "not_built"):
        held = entry.get(part, [])
        held = [held] if part == "value" and part in entry else held
        if not isinstance(held, list) or not all(isinstance(x, str) for x in held):
            raise NotBuiltFor("%s: %s = %r" % (where, part, held))
        for name in set(map(name_of, held)):
            if place.setdefault(name, part) != part:
                raise NotBuiltFor("%s: %r stands under %s and under %s" % (
                    where, name, place[name], part))


def check_keys(spec):
    """IC-94: no key is missing, none is unknown, no label has two states, and no setting
    that is not built."""
    sid, kind = spec["spec_id"], spec["strategy"] + "-" + spec["family"]
    if not {"fixed", "settings", "manifest_fields"} <= set(spec):
        raise NotBuiltFor("%s: a block is missing" % sid)
    b2 = sid.startswith("B2") and kind != "B-code"
    more = " vol_target vol_returns vol_divisor" + " cap" * (kind == "B-paper") if b2 else ""
    names = [("fixed", spec["fixed"], KEYS[kind] + more),
             ("settings", spec["settings"], SETTING_KEYS[kind] + " vol_window_rule" * b2)]
    fields = spec["manifest_fields"]
    if not isinstance(fields, dict if spec["family"] == "exec" else type(None)):
        raise NotBuiltFor("%s: manifest_fields = %r" % (sid, fields))    # {} is not null
    if spec["family"] == "exec":
        names.append(("manifest_fields", fields, " ".join(MANIFEST)))
    for block, x, keys in names:
        if set(x) != set(keys.split()):
            raise NotBuiltFor("%s: %s has other keys: %s" % (
                sid, block, sorted(set(x) ^ set(keys.split()))))
    for k, v in spec["settings"].items():
        one_state("%s: %s" % (sid, k), v, INSIDE["settings"])
        for key, x in STANDS_FOR.get((k, v["value"]), {}).items():
            if spec["fixed"][key] != x:
                raise NotBuiltFor("%s: %s = %r under %s = %r" % (
                    sid, key, spec["fixed"][key], k, v["value"]))
        if not {v["value"], *v["defined_alternatives"]} <= set(SETTINGS[k]):
            raise NotBuiltFor("%s: %s = %r" % (sid, k, [v["value"]] + v["defined_alternatives"]))
    for k, v in (fields or {}).items():
        one_state("%s: %s" % (sid, k), v, INSIDE[k])
        listed = v["values"] if k == "margin_scenarios" else v["scenarios"]
        listed = listed + v["defined_alternatives"]
        if not set(listed) <= MANIFEST[k] or v.get("value", "CM-bar") != "CM-bar" or \
                k == "margin_scenarios" and set(v["cap_table"]) != set(listed):
            raise NotBuiltFor("%s: %s" % (sid, k))


def check_fixed(spec):
    check_keys(spec)
    x = spec["fixed"]
    allowed = dict(BUILT, entry_levels=(LEVELS[spec["strategy"]],),
                   target_test=("strictly through", "touch") if spec["family"] == "nb"
                   else ("touch", "through") + ("through by one tick",) * ("tick" in x))
    if "vol_target" in x:
        cap = x.get("cap", "cap_d")
        allowed["sizing"] = ("floor(A*min(%s, %s/sd)/Oday)%s" % (
            cap, x["vol_target"], ", by side" if spec["family"] == "exec" else ""),)
    else:
        allowed["sizing"] = ("floor(A/Oday)",)
    read = READ
    if spec["family"] == "code":
        allowed["position_rule"] = ("B1-code",)
        scaled = x["sizing_type"] == "vol_target"
        for k, v in BY_LISTING.get(x["listing"], {}).items():
            allowed[k] = (v if k != "volatility" or scaled else None,)
        if not scaled:                                  # listed, and used by B2 only
            read = READ - {"target_vol", "max_leverage"}
            allowed.update(target_vol=("0.02",), max_leverage=("4",))
    for k, v in x.items():
        if k not in read and v not in allowed.get(k, ()):
            raise NotBuiltFor("%s: %s = %r" % (spec["spec_id"], k, v))


class Config:
    """Everything one run needs to know, read from the specification file."""


def load_spec(spec_id):
    if spec_id not in _cache:
        with open(os.path.join(SPECS, spec_id + ".md"), "rb") as f:
            raw = f.read()
        block = re.search(r"```json\n(.*?)\n```", raw.decode("utf-8"), re.S).group(1)
        spec = json.loads(block)
        # IC-94: of the file, only the three blocks count. "B1-exec.text": Strategy B, exec
        spec.update(spec_id=spec_id, strategy=spec_id[0],
                    family=re.match(r"[AB]\d?-([a-z]+)", spec_id).group(1))
        check_fixed(spec)
        _cache[spec_id] = (spec, hashlib.sha256(raw).hexdigest())
    return _cache[spec_id]


def own_settings(spec_id):
    """What a refused run shows: the file's values, before any override."""
    if spec_id not in SPEC_IDS:
        return None
    spec = load_spec(spec_id)[0]
    return dict({k: v["value"] for k, v in spec["settings"].items()},
                A_0=spec["fixed"]["A_0"])


def configure(run, test_inputs=None):
    if run.get("spec_id") not in SPEC_IDS:
        raise Refused("unknown_spec")
    spec, digest = load_spec(run["spec_id"])            # IC-94: before any other refusal
    if set(run) - RUN_FIELDS:
        raise Refused("unknown_field")
    c = Config()
    c.spec_id, c.spec_hash = run["spec_id"], digest
    c.family, c.strategy = spec["family"], spec["strategy"]
    c.instrument, c.run_class = spec["instrument"], spec["run_class"]
    c.fixed = spec["fixed"]
    c.settings = {k: v["value"] for k, v in spec["settings"].items()}
    c.A_0 = c.fixed["A_0"]
    if not _object(test_inputs):
        raise Refused("test_input_not_defined")
    c.test = _test_inputs(c, run, test_inputs or {})
    c.target_R = c.test.get("target_R", spec["settings"].get("target_R", {}).get("value"))
    c.A_0 = c.test.get("A_0", c.A_0)
    if not _object(run.get("overrides")):
        raise Refused("setting_not_defined")
    for k, v in (run.get("overrides") or {}).items():
        s = spec["settings"].get(k)
        if s is None or v not in [s["value"]] + s["defined_alternatives"]:
            raise Refused("setting_not_defined")
        c.settings[k] = v
    c.get = c.settings.get
    c.settings_out = dict(c.settings, A_0=c.fixed["A_0"])
    c.caps = (spec["manifest_fields"] or {}).get("margin_scenarios", {}).get("cap_table")
    costs = (spec["manifest_fields"] or {}).get("cost_model", {})
    c.costs = costs.get("scenarios", []) + costs.get("defined_alternatives", [])
    c.history_start = run["history_start"]
    c.first, c.last = run["first"], run["last"]
    _entry_level(c, run)
    _delays(c, run)
    _margin(c, run)
    _cost(c, run)
    return c


def _object(x):
    """IC-87: a field that holds an object, or nothing."""
    return x is None or isinstance(x, dict)


def _number(v, least, strict):
    x = dec(v) if isinstance(v, str) else None
    return x is not None and (x > least if strict else x >= least)


def _test_inputs(c, run, t):
    """IC-89: numbers a test hands over beside the run. Never part of a run."""
    ex = c.family == "exec"
    good = {"target_R": lambda v: c.spec_id == "A-nb2025" and _number(v, 0, True),
            "A_0": lambda v: _number(v, 0, False),
            "cap": lambda v: ex and run.get("margin") is None and isinstance(v, dict) and
            set(v) == {"long", "short"} and all(_number(x, 0, True) for x in v.values()),
            "cost": lambda v: ex and run.get("cost") is None and isinstance(v, dict) and
            set(v) == {"s_in", "s_out", "s_stop", "c"} and
            all(_number(x, 0, False) for x in v.values())}
    if any(k not in good or not good[k](v) or
           _object(run.get("overrides")) and k in (run.get("overrides") or {})
           for k, v in t.items()):
        raise Refused("test_input_not_defined")
    return t


def _entry_level(c, run):
    c.level = run.get("entry_level")
    allowed = c.fixed["entry_levels"] if c.family == "exec" else [None]
    if c.level not in allowed:
        raise Refused("entry_level_not_defined")


def _delays(c, run):
    """SPEC 2.1: 0 < delta < 60 s, strictly, at E1 and E2. E0 sets delta = 0."""
    c.feed = c.wait = c.proc = c.tx = Fraction(0)
    c.lambda_stop = None
    if c.family != "exec":
        return
    if c.level != "E0":
        if not _object(run.get("delays")):
            raise Refused("delay_condition")
        d = run.get("delays") or {}
        parts = [dec(d[k]) if isinstance(d.get(k), str) else None
                 for k in ("feed", "wait", "proc", "tx")]
        if None in parts or min(parts) < 0 or not 0 < sum(parts) < 60:
            raise Refused("delay_condition")
        c.feed, c.wait, c.proc, c.tx = parts
    if c.strategy == "A":
        lam = run.get("lambda_stop")
        lam = dec(lam) if isinstance(lam, str) else None
        if lam is None or lam <= 0:
            raise Refused("delay_condition")
        c.lambda_stop = lam


def _margin(c, run):
    m = run.get("margin")
    c.cap = None
    if c.family != "exec":
        if m is not None:
            raise Refused("margin_not_defined")
        if c.strategy == "A" and c.family == "paper" or c.spec_id == "B2-paper":
            cap = Fraction(c.fixed["cap"])
            c.cap = {1: cap, -1: cap}
        return
    m = m if isinstance(m, dict) else {}
    if "cap" in c.test:                                 # IC-89
        lo, sh = c.test["cap"]["long"], c.test["cap"]["short"]
    elif set(m) == {"scenario"} and isinstance(m["scenario"], str) and m["scenario"] in c.caps:
        lo, sh = c.caps[m["scenario"]]
    else:
        raise Refused("margin_not_defined")
    c.cap = {1: Fraction(lo), -1: Fraction(sh)}


def _cost(c, run):
    """Per-share costs: entry s_in, market exit s_out, stop exit s_stop, commission."""
    k = run.get("cost")
    if c.family != "exec":
        if k is not None:
            raise Refused("cost_not_defined")
        slip = Fraction(c.fixed.get("slippage_per_share", "0"))
        c.s_in = c.s_out = slip
        c.s_stop = Fraction(0)
        c.c = Fraction(c.fixed["commission_per_share"])
        return
    k = k if isinstance(k, dict) else {}
    name = k.get("scenario") if isinstance(k.get("scenario"), str) else None
    table = {
        "Gross": (0, 0, 0, 0),
        "Paper cost": (0, 0, 0, "0.0005") if c.strategy == "A"
        else ("0.001", "0.001", 0, "0.0035"),       # IC-34: s_stop is 0
        "S1": (CENT, CENT, CENT, "0.0035"),
        "S2": (2 * CENT, 2 * CENT, 2 * CENT, "0.0035")}
    if "cost" in c.test:                                # IC-89
        vals = [c.test["cost"][x] for x in ("s_in", "s_out", "s_stop", "c")]
    elif name in table and name in c.costs and set(k) == {"scenario"}:
        vals = table[name]
    elif name == "Grid" and any(x.startswith("Grid") for x in c.costs) and set(k) == {"scenario", "s_in", "s_out", "s_stop", "c"}:
        vals = [dec(k[x]) if isinstance(k[x], str) else None
                for x in ("s_in", "s_out", "s_stop", "c")]
        if any(v is None or v < 0 for v in vals):
            raise Refused("cost_not_defined")
        if not (                                        # IC-86: the levels of VAL 5
                vals[0] == vals[1] and {vals[0], vals[2]} <= GRID and
                vals[3] in (Fraction(table["Paper cost"][3]), Fraction("0.0035"),
                            Fraction("0.005"))):
            raise Refused("cost_not_defined")
    else:
        raise Refused("cost_not_defined")
    c.s_in, c.s_out, c.s_stop, c.c = [Fraction(v) for v in vals]
