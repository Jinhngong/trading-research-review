"""The specification file's configuration block, the run, the test inputs handed
over beside it, and the refusals (INTERFACE §2, IC-89)."""

import copy
import json
import os
import re
from fractions import Fraction

from .decimals import exact
from .frozen import BLOCKS, GRID, SpecError, check_blocks

SPEC_IDS = (
    "A1-paper.touch", "A1-paper.through", "A2-paper.touch", "A2-paper.through",
    "A-nb2025", "A-nb2026", "A1-exec", "A2-exec",
    "B0-paper", "B1-paper", "B2-paper",
    "B1-code-py", "B1-code-matlab", "B2-code-py", "B2-code-matlab",
    "B1-exec.text", "B1-exec.code", "B2-exec.text", "B2-exec.code",
)

RUN_KEYS = frozenset((
    "spec_id", "overrides", "history_start", "first", "last", "entry_level",
    "delays", "lambda_stop", "cost", "margin",
))

LABEL = "prototype, provisional configuration"


class Refusal(Exception):
    """A run the interface refuses.  `reason` is one of INTERFACE §2.
    `settings` are the file's own values, before any override, whatever the
    reason, and None for an unknown spec ID; build_config fills them in."""

    def __init__(self, reason):
        Exception.__init__(self, reason)
        self.reason = reason
        self.settings = None


class Costs(object):
    """CM-bar parameters in $/share (SPEC §5.1).  I and f are zero (§5.1)."""

    def __init__(self, s_in, s_out, s_stop, c):
        self.s_in = s_in
        self.s_out = s_out
        self.s_stop = s_stop
        self.c = c


class Config(object):
    """Everything one run needs, after the refusals have been tested."""

    def __init__(self, spec, run_spec, settings, test_values):
        self.spec_id = spec["spec_id"]
        self.strategy = spec["strategy"]
        self.family = spec["family"]
        self.fixed = spec["fixed"]
        self.settings = settings
        # A test input stands beside the settings and never among them (IC-89).
        self.test_values = test_values
        self.A_0 = test_values.get("A_0", Fraction(spec["fixed"]["A_0"]))
        self.target_R = None     # double, notebook files; infinity: no target
        if spec["family"] == "nb":
            self.target_R = float(test_values.get("target_R", settings["target_R"]))
        self.cap_table = None       # {scenario: [long, short]}, -exec files (IC-32)
        self.cost_scenarios = None  # those the file lists, -exec files (IC-94)
        if spec["family"] == "exec":
            fields = spec["manifest_fields"]
            self.cap_table = fields["margin_scenarios"]["cap_table"]
            cost = fields["cost_model"]
            self.cost_scenarios = [
                "Grid" if label == GRID else label  # as a run asks for it (IC-94)
                for label in cost["scenarios"] + cost["defined_alternatives"]]
        self.run_as_given = copy.deepcopy(run_spec)
        self.history_start = run_spec.get("history_start")
        self.first = run_spec.get("first")
        self.last = run_spec.get("last")
        self.entry_level = run_spec.get("entry_level")
        self.delays = None       # dict of Fractions, -exec files
        self.lambda_stop = None  # Fraction, Strategy A -exec files
        self.caps = None         # {1: long cap, -1: short cap}, -exec files
        self.costs = None        # Costs, paper and -exec files

    @property
    def is_exec(self):
        return self.family == "exec"

    @property
    def is_paper(self):
        return self.family == "paper"


def specs_dir():
    """specs/ beside the package; the environment variable overrides it."""
    override = os.environ.get("SPECS_DIR")
    if override:
        return override
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(os.path.dirname(here), "specs")


def load_spec(spec_id):
    """The three blocks of one specification file, and the kind of file that its
    ID stands for.  No other key is read or compared (IC-94)."""
    path = os.path.join(specs_dir(), spec_id + ".md")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    block = re.search(r"```json\n(.*?)\n```", text, re.S)
    if block is None:
        raise SpecError("no configuration block in " + path)
    given = json.loads(block.group(1))
    if not isinstance(given, dict):
        raise SpecError("the configuration block is no object in " + path)
    spec = {name: given[name] for name in BLOCKS if name in given}
    # The ID under which the run names the file decides its kind; the key `spec_id`
    # inside the file is not read (IC-94, "The block `manifest_fields`").
    # "A1-paper.touch": strategy A, family paper.
    spec.update(spec_id=spec_id, strategy=spec_id[0], family=_family(spec_id))
    # IC-94, "Order": before every refusal but `unknown_spec`.
    check_blocks(spec)
    return spec


def _family(spec_id):
    return next(name for name in ("paper", "nb", "code", "exec") if "-" + name in spec_id)


def build_config(run_spec, test_inputs=None):
    """Test the refusals in the order of INTERFACE §2 and return a Config."""
    spec_id = run_spec.get("spec_id")
    if spec_id not in SPEC_IDS:
        raise Refusal("unknown_spec")
    spec = load_spec(spec_id)
    try:
        return _tested_config(spec, run_spec, test_inputs)
    except Refusal as refusal:
        refusal.settings = _own_values(spec)
        raise


def _tested_config(spec, run_spec, test_inputs):
    if not set(run_spec) <= RUN_KEYS:
        raise Refusal("unknown_field")
    overrides = run_spec.get("overrides")
    test_values = _read_test_inputs(
        spec, run_spec, overrides if isinstance(overrides, dict) else {}, test_inputs)
    if test_values is None:
        raise Refusal("test_input_not_defined")
    settings = _resolve_settings(spec, overrides)
    config = Config(spec, run_spec, settings, test_values)
    _check_entry_level(config)
    _check_delays(config, run_spec)
    _check_margin(config, run_spec.get("margin"))
    _check_cost(config, run_spec.get("cost"))
    return config


# -- test inputs (IC-89) ---------------------------------------------------

_COST_KEYS = ("s_in", "s_out", "s_stop", "c")
_CAP_KEYS = ("long", "short")


def _read_test_inputs(spec, run_spec, overrides, given):
    """{name: exact value}, or None when IC-89 does not allow what is given."""
    if given is None or given == {}:
        return {}  # an ordinary run; an empty object is the same as none
    if not isinstance(given, dict):
        return None
    is_exec = spec["family"] == "exec"
    takes = {"A_0": True, "target_R": spec["spec_id"] == "A-nb2025",
             "cap": is_exec, "cost": is_exec}
    # The field of the run that each test input replaces: `cost` and `margin` set
    # to anything but null, or the key of the same name in `overrides`, at any
    # value, the file's own included.
    also_set = {"A_0": "A_0" in overrides, "target_R": "target_R" in overrides,
                "cap": run_spec.get("margin") is not None,
                "cost": run_spec.get("cost") is not None}
    values = {}
    for name, value in given.items():
        if not takes.get(name) or also_set[name]:
            return None
        values[name] = _READERS[name](value)
        if values[name] is None:
            return None
    return values


def _above_zero(value):  # `inf` and a JSON number are no decimal strings
    number = exact(value)
    return number if number is not None and number > 0 else None


def _zero_or_more(value):
    number = exact(value)
    return number if number is not None and number >= 0 else None


def _object_of(keys, read_one):
    """A reader for an object with exactly these keys, returned in this order."""
    def read(value):
        if not isinstance(value, dict) or set(value) != set(keys):
            return None
        parts = [read_one(value[key]) for key in keys]
        return None if None in parts else parts
    return read


_READERS = {"target_R": _above_zero, "A_0": _zero_or_more,
            "cap": _object_of(_CAP_KEYS, _above_zero),
            "cost": _object_of(_COST_KEYS, _zero_or_more)}


# -- the run -----------------------------------------------------------------

def _own_values(spec):
    """The file's own value of each setting."""
    return {name: entry["value"] for name, entry in spec["settings"].items()}


def _resolve_settings(spec, overrides):
    """Defaults, then overrides.  Only the default or a defined alternative is
    accepted, so a NOT BUILT value is refused like any unknown one.  IC-89 makes
    no exception: `A_0` is no setting of any file, and `target_R` is one of the
    two notebook files, at the file's own value only."""
    settings = _own_values(spec)
    if overrides is None:
        return settings
    if not isinstance(overrides, dict):
        raise Refusal("setting_not_defined")  # IC-87: not an object
    for name, value in overrides.items():
        entry = spec["settings"].get(name)
        allowed = [] if entry is None else (
            [entry["value"]] + entry["defined_alternatives"])
        if value not in allowed:
            raise Refusal("setting_not_defined")
        settings[name] = value
    return settings


def _check_entry_level(config):
    # IC-79: a level given to a file without one is refused; so are a margin
    # scenario and a cost, below.  Delays and lambda_stop are ignored there.
    levels = config.fixed["entry_levels"] if config.is_exec else [None]
    if config.entry_level not in levels:
        raise Refusal("entry_level_not_defined")


def _check_delays(config, run_spec):
    """SPEC §2.1 timing condition: 0 < Δ < 60 s, each part zero or more."""
    if not config.is_exec:
        return  # IC-87: a field that a run does not use is not looked at
    names = ("feed", "wait", "proc", "tx")
    if config.entry_level == "E0":
        # §2.1: E0 sets Δ = 0 whatever is declared, and does not look (IC-87).
        config.delays = {name: Fraction(0) for name in names}
    else:
        declared = run_spec.get("delays")
        if not isinstance(declared, dict):  # IC-87; `null` has no four delays
            raise Refusal("delay_condition")
        # AMBIGUOUS: (AMB-61) IC-87 refuses an extra key inside `cost` and `margin` and says nothing of `delays`; it is ignored.
        delays = {name: exact(declared.get(name)) for name in names}
        if (any(part is None or part < 0 for part in delays.values())
                or not 0 < sum(delays.values()) < 60):
            raise Refusal("delay_condition")
        config.delays = delays
    if config.strategy == "A":
        # IC-79: tested at every entry level, E0 included.
        config.lambda_stop = exact(run_spec.get("lambda_stop"))
        if config.lambda_stop is None or config.lambda_stop <= 0:
            raise Refusal("delay_condition")


def _check_margin(config, margin):
    """SPEC §3 and IC-32: the caps are the printed figures of the file.  An
    extra key is refused (IC-87)."""
    if "cap" in config.test_values:  # IC-89: used as cap_d; `margin` is null
        pair = config.test_values["cap"]
    elif not config.is_exec:
        if margin is not None:
            raise Refusal("margin_not_defined")
        return
    else:
        scenario = margin.get("scenario") if isinstance(margin, dict) else None
        if not isinstance(scenario, str) or scenario not in config.cap_table or (
                set(margin) != {"scenario"}):
            raise Refusal("margin_not_defined")
        pair = [Fraction(cap) for cap in config.cap_table[scenario]]
    config.caps = {1: pair[0], -1: pair[1]}


# SPEC §5.4.  "Paper cost" differs by strategy; its s_stop is 0 (IC-34).
_SCENARIOS = {
    "A": {"Paper cost": ("0", "0", "0", "0.0005")},
    "B": {"Paper cost": ("0.001", "0.001", "0", "0.0035")},
    "both": {
        "Gross": ("0", "0", "0", "0"),
        "S1": ("0.01", "0.01", "0.01", "0.0035"),
        "S2": ("0.02", "0.02", "0.02", "0.0035"),
    },
}

# The levels of the grid (SPEC §5.4, IC-86).  The paper's own commission is a
# third level of c.
_GRID_SLIPPAGE = frozenset(Fraction(level) for level in (
    "0", "0.0025", "0.005", "0.01", "0.015", "0.02", "0.03"))
_GRID_COMMISSION = ("0.0035", "0.005")


def _check_cost(config, cost):
    if "cost" in config.test_values:  # IC-89: `cost` of the run is null
        config.costs = Costs(*config.test_values["cost"])
        return
    if not config.is_exec:
        if cost is not None:
            raise Refusal("cost_not_defined")
        if config.is_paper:
            config.costs = _paper_costs(config)
        return
    parts = _cost_values(cost, config.strategy) if isinstance(cost, dict) else None
    if parts is None or cost["scenario"] not in config.cost_scenarios:
        raise Refusal("cost_not_defined")
    config.costs = Costs(*parts)


def _cost_values(cost, strategy):
    """[s_in, s_out, s_stop, c], or None when the interface refuses `cost`.  An
    extra key is refused (IC-87)."""
    named = dict(_SCENARIOS["both"], **_SCENARIOS[strategy])
    scenario, given = cost.get("scenario"), set(cost) - {"scenario"}
    if not isinstance(scenario, str):
        return None
    if scenario in named:
        return None if given else [Fraction(part) for part in named[scenario]]
    if scenario != "Grid" or given != set(_COST_KEYS):
        return None
    parts = [exact(cost[name]) for name in _COST_KEYS]
    if None in parts:
        return None
    s_in, s_out, s_stop, c = parts  # IC-86: the levels of VAL §5 and no others
    commissions = _GRID_COMMISSION + (named["Paper cost"][3],)
    if (s_in != s_out or not {s_in, s_stop} <= _GRID_SLIPPAGE
            or c not in [Fraction(level) for level in commissions]):
        return None
    return parts


def _paper_costs(config):
    """The paper's own costs, from the configuration block.  Strategy A has no
    slippage (§1.1; frozen.py stops at any other value than zero); Strategy B
    pays it on every order (§4.4)."""
    slip = Fraction(config.fixed["slippage" if config.strategy == "A"
                                 else "slippage_per_share"])
    return Costs(slip, slip, slip, Fraction(config.fixed["commission_per_share"]))
