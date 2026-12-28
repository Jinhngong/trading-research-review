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


class Config:
    """Everything one run needs to know, read from the specification file."""


def load_spec(spec_id):
    if spec_id not in _cache:
        with open(os.path.join(SPECS, spec_id + ".md"), "rb") as f:
            raw = f.read()
        block = re.search(r"```json\n(.*?)\n```", raw.decode("utf-8"), re.S).group(1)
        _cache[spec_id] = (json.loads(block), hashlib.sha256(raw).hexdigest())
    return _cache[spec_id]


def configure(run):
    if run.get("spec_id") not in SPEC_IDS:
        raise Refused("unknown_spec")
    if set(run) - RUN_FIELDS:
        raise Refused("unknown_field")
    spec, digest = load_spec(run["spec_id"])
    c = Config()
    c.spec_id, c.spec_hash = run["spec_id"], digest
    c.family, c.strategy = spec["family"], spec["strategy"]
    c.instrument, c.run_class = spec["instrument"], spec["run_class"]
    c.fixed = spec["fixed"]
    c.settings = {k: v["value"] for k, v in spec["settings"].items()}
    c.A_0 = c.fixed["A_0"]
    for k, v in (run.get("overrides") or {}).items():
        if k == "A_0":
            if not isinstance(v, str) or dec(v) is None:
                raise Refused("setting_not_defined")
            c.A_0 = v
            continue
        s = spec["settings"].get(k)
        if s is None or v not in [s["value"]] + s["defined_alternatives"]:
            raise Refused("setting_not_defined")
        c.settings[k] = v
    c.get = c.settings.get
    c.settings_out = dict(c.settings, A_0=c.A_0)
    c.history_start = run["history_start"]
    c.first, c.last = run["first"], run["last"]
    _entry_level(c, run)
    _delays(c, run)
    _margin(c, run)
    _cost(c, run)
    return c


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
    m = m or {}
    if m.get("scenario") in c.fixed["cap_table"] and set(m) == {"scenario"}:
        lo, sh = c.fixed["cap_table"][m["scenario"]]
    elif m.get("scenario") == "fixture" and set(m) == {"scenario", "long", "short"}:
        lo, sh = [dec(m[x]) if isinstance(m[x], str) else None for x in ("long", "short")]
        if lo is None or sh is None or min(lo, sh) <= 0:        # IC-87
            raise Refused("margin_not_defined")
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
    name = (k or {}).get("scenario")
    table = {
        "Gross": (0, 0, 0, 0),
        "Paper cost": (0, 0, 0, "0.0005") if c.strategy == "A"
        else ("0.001", "0.001", 0, "0.0035"),       # IC-34: s_stop is 0
        "S1": (CENT, CENT, CENT, "0.0035"),
        "S2": (2 * CENT, 2 * CENT, 2 * CENT, "0.0035")}
    if name in table and set(k) == {"scenario"}:
        vals = table[name]
    elif name in ("Grid", "fixture") and set(k) == {"scenario", "s_in", "s_out",
                                                    "s_stop", "c"}:
        vals = [dec(k[x]) if isinstance(k[x], str) else None
                for x in ("s_in", "s_out", "s_stop", "c")]
        if any(v is None or v < 0 for v in vals):
            raise Refused("cost_not_defined")
        if name == "Grid" and not (                     # IC-86: the levels of VAL 5
                vals[0] == vals[1] and {vals[0], vals[2]} <= GRID and
                vals[3] in (Fraction(table["Paper cost"][3]), Fraction("0.0035"),
                            Fraction("0.005"))):
            raise Refused("cost_not_defined")
    else:
        raise Refused("cost_not_defined")
    c.s_in, c.s_out, c.s_stop, c.c = [Fraction(v) for v in vals]
