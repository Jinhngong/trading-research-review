"""The specification file's configuration block, the run, and the refusals
(INTERFACE §2)."""

import copy
import json
import os
import re
from decimal import Decimal, InvalidOperation
from fractions import Fraction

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
    """A run the interface refuses.  `reason` is one of INTERFACE §2."""

    def __init__(self, reason, settings=None):
        Exception.__init__(self, reason)
        self.reason = reason
        self.settings = settings


class Costs(object):
    """CM-bar parameters in $/share (SPEC §5.1).  I and f are zero (§5.1)."""

    def __init__(self, s_in, s_out, s_stop, c):
        self.s_in = s_in
        self.s_out = s_out
        self.s_stop = s_stop
        self.c = c


class Config(object):
    """Everything one run needs, after the refusals have been tested."""

    def __init__(self, spec, run_spec, settings):
        self.spec_id = spec["spec_id"]
        self.strategy = spec["strategy"]
        self.family = spec["family"]
        self.fixed = spec["fixed"]
        self.settings = settings
        self.A_0 = settings["A_0"]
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
    """Read the configuration block of one specification file."""
    path = os.path.join(specs_dir(), spec_id + ".md")
    with open(path, encoding="utf-8") as handle:
        text = handle.read()
    block = re.search(r"```json\n(.*?)\n```", text, re.S)
    if block is None:
        raise ValueError("no configuration block in " + path)
    spec = json.loads(block.group(1))
    if spec["spec_id"] != spec_id:
        raise ValueError("configuration block of another file in " + path)
    return spec


def decimal_or_none(value):
    """A finite decimal as a Fraction, else None."""
    if value is None or isinstance(value, bool):
        return None
    try:
        number = Decimal(str(value).strip())
    except InvalidOperation:
        return None
    return Fraction(number) if number.is_finite() else None


def build_config(run_spec):
    """Test the refusals in the order of INTERFACE §2 and return a Config."""
    spec_id = run_spec.get("spec_id")
    if spec_id not in SPEC_IDS:
        raise Refusal("unknown_spec")
    spec = load_spec(spec_id)
    if not set(run_spec) <= RUN_KEYS:
        raise Refusal("unknown_field", _defaults(spec))
    settings = _resolve_settings(spec, run_spec.get("overrides") or {})
    config = Config(spec, run_spec, settings)
    _check_entry_level(config)
    _check_delays(config, run_spec)
    _check_margin(config, run_spec.get("margin"))
    _check_cost(config, run_spec.get("cost"))
    return config


def _defaults(spec):
    settings = {name: entry["value"] for name, entry in spec["settings"].items()}
    settings["A_0"] = spec["fixed"]["A_0"]
    return settings


def _resolve_settings(spec, overrides):
    """Defaults, then overrides.  Only the default or a defined alternative is
    accepted, so a NOT BUILT value is refused like any unknown one."""
    settings = _defaults(spec)
    for name, value in overrides.items():
        if name == "A_0":
            if not isinstance(value, str) or decimal_or_none(value) is None:
                raise Refusal("setting_not_defined", _defaults(spec))
        else:
            entry = spec["settings"].get(name)
            allowed = [] if entry is None else (
                [entry["value"]] + entry["defined_alternatives"])
            if value not in allowed:
                raise Refusal("setting_not_defined", _defaults(spec))
        settings[name] = value
    return settings


def _check_entry_level(config):
    # IC-79: a level given to a file without one is refused; so are a margin
    # scenario and a cost, below.  Delays and lambda_stop are ignored there.
    levels = config.fixed["entry_levels"] if config.is_exec else [None]
    if config.entry_level not in levels:
        raise Refusal("entry_level_not_defined", config.settings)


def _check_delays(config, run_spec):
    """SPEC §2.1 timing condition: 0 < Δ < 60 s, each part zero or more."""
    if not config.is_exec:
        return
    names = ("feed", "wait", "proc", "tx")
    if config.entry_level == "E0":
        # §2.1: E0 sets Δ = 0 whatever is declared.
        config.delays = {name: Fraction(0) for name in names}
    else:
        declared = run_spec.get("delays") or {}
        delays = {name: decimal_or_none(declared.get(name)) for name in names}
        if (any(part is None or part < 0 for part in delays.values())
                or not 0 < sum(delays.values()) < 60):
            raise Refusal("delay_condition", config.settings)
        config.delays = delays
    if config.strategy == "A":
        # IC-79: tested at every entry level, E0 included.
        config.lambda_stop = decimal_or_none(run_spec.get("lambda_stop"))
        if config.lambda_stop is None or config.lambda_stop <= 0:
            raise Refusal("delay_condition", config.settings)


def _check_margin(config, margin):
    """SPEC §3 and IC-32: the caps are the printed figures of the file.  An
    extra key is refused (IC-87)."""
    if not config.is_exec:
        if margin is not None:
            raise Refusal("margin_not_defined", config.settings)
        return
    scenario = margin.get("scenario") if isinstance(margin, dict) else None
    if scenario == "fixture" and set(margin) == {"scenario", "long", "short"}:
        pair = [decimal_or_none(margin["long"]), decimal_or_none(margin["short"])]
        if any(cap is None or cap <= 0 for cap in pair):  # IC-87
            raise Refusal("margin_not_defined", config.settings)
    elif scenario in config.fixed["cap_table"] and set(margin) == {"scenario"}:
        pair = [Fraction(cap) for cap in config.fixed["cap_table"][scenario]]
    else:
        raise Refusal("margin_not_defined", config.settings)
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

_COST_KEYS = ("s_in", "s_out", "s_stop", "c")
# The levels of the grid (SPEC §5.4, IC-86).  The paper's own commission is a
# third level of c.
_GRID_SLIPPAGE = frozenset(Fraction(level) for level in (
    "0", "0.0025", "0.005", "0.01", "0.015", "0.02", "0.03"))
_GRID_COMMISSION = ("0.0035", "0.005")


def _check_cost(config, cost):
    if not config.is_exec:
        if cost is not None:
            raise Refusal("cost_not_defined", config.settings)
        if config.is_paper:
            config.costs = _paper_costs(config)
        return
    parts = _cost_values(cost, config.strategy) if isinstance(cost, dict) else None
    if parts is None:
        raise Refusal("cost_not_defined", config.settings)
    config.costs = Costs(*parts)


def _cost_values(cost, strategy):
    """[s_in, s_out, s_stop, c], or None when the interface refuses `cost`.  An
    extra key is refused (IC-87)."""
    named = dict(_SCENARIOS["both"], **_SCENARIOS[strategy])
    scenario, given = cost.get("scenario"), set(cost) - {"scenario"}
    if scenario in named:
        return None if given else [Fraction(part) for part in named[scenario]]
    if scenario not in ("Grid", "fixture") or given != set(_COST_KEYS):
        return None
    parts = [decimal_or_none(cost[name]) for name in _COST_KEYS]
    if any(part is None or part < 0 for part in parts):
        return None
    if scenario == "Grid":  # IC-86; "fixture" takes any four such values
        s_in, s_out, s_stop, c = parts
        commissions = _GRID_COMMISSION + (named["Paper cost"][3],)
        if (s_in != s_out or not {s_in, s_stop} <= _GRID_SLIPPAGE
                or c not in [Fraction(level) for level in commissions]):
            return None
    return parts


def _paper_costs(config):
    """The paper's own costs, from the configuration block.  Strategy A has no
    slippage (§1.1); Strategy B pays it on every order (§4.4)."""
    slip = Fraction(config.fixed.get("slippage_per_share",
                                     config.fixed.get("slippage", "0")))
    return Costs(slip, slip, slip, Fraction(config.fixed["commission_per_share"]))
