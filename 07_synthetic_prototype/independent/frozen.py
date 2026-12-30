"""The blocks of a specification file against this program (IC-94): `fixed`,
`settings` and `manifest_fields`.

Every key of a block is listed here once: either its value is taken from the
file, and only its form is tested, or the program was written for certain values
and holds them, and any other value stops it.  A key that is missing or unknown
stops it as well, so none can be passed over.  A `not_built` list is read only
to see that none of its labels stands anywhere else.  State labels, `decision`,
`defined_in` and the notes are for people: their keys are known, their content
is not read."""

from .decimals import exact


class SpecError(ValueError):
    """A specification file says something this program does not implement."""


# Forms of a value that the program takes from the file.
ABOVE_ZERO = "a decimal string above zero"
ZERO_OR_MORE = "a decimal string of zero or more"
COUNT = "a whole number above zero"

_DOUBLES = ["IEEE double, coded order"]


BLOCKS = ("fixed", "settings", "manifest_fields")


def check_blocks(spec):
    """Stop when a block holds a key or a value that is not implemented, or
    contradicts itself or another block."""
    name = spec["spec_id"] + ": "
    if not set(BLOCKS) <= set(spec):
        raise SpecError(name + "a block is missing")
    _check_settings(spec, name + "settings")
    _check_fixed(spec, name + "fixed")
    _check_manifest_fields(spec, name + "manifest_fields")


def _stop(where, found, expected):
    raise SpecError("%s is %r; this program implements %s" % (where, found, expected))


def _check_keys(block, known, where, optional=()):
    if not isinstance(block, dict):
        _stop(where, block, "an object")
    unknown, missing = set(block) - set(known) - set(optional), set(known) - set(block)
    if unknown or missing:
        raise SpecError("%s: unknown keys %s, missing keys %s" % (
            where, sorted(unknown), sorted(missing)))


def _check_list(labels, known, where):
    """A list of alternatives or scenarios: each one is implemented."""
    if not isinstance(labels, list) or any(label not in known for label in labels):
        _stop(where, labels, known)


def _check_one_state(in_use, entry, where):
    """IC-94, "One label, one state": a label is in use, a defined alternative or
    not built, also when the program implements the rule it names."""
    not_built = entry["not_built"]
    if not isinstance(not_built, list) or not all(isinstance(x, str) for x in not_built):
        _stop(where + ".not_built", not_built, "a list of labels")
    # Sets: a label that stands twice in the same list is no contradiction (IC-94).
    places = [set(map(_name, labels))
              for labels in (in_use, entry["defined_alternatives"], not_built)]
    twice = (places[0] & places[1]) | (places[0] & places[2]) | (places[1] & places[2])
    if twice:
        raise SpecError("%s: listed in two places: %s" % (where, sorted(twice)))


def _name(label):
    """The text before the first comma, without the white space around it and
    without regard to case (IC-94). It serves this test only; everywhere else a
    label counts as it is written."""
    # White space and case are those of Unicode (IC-94, "One label, one state"): a
    # no-break space is cut off, and `Groß` has the name of `Gross`.
    return label.split(",", 1)[0].strip().casefold()


# -- settings ----------------------------------------------------------------

_ENTRY = ("value", "state", "decision", "defined_alternatives", "alternatives_state",
          "not_built", "defined_in")

# What each setting can be: its value or an alternative that a run may ask for.
SETTINGS = {
    "equity_rule": ["compound", "fre"],
    "opening_gap_record": ["by_cause", "unpriced_any"],
    "lifetime_rule": ["F-AX3", "SG-reopen", "SG-nextbar"],
    "notrade_record": ["zero_no_fill", "nextbar_fill", "unpriced"],
    "pc_rule": ["carry_verified", "strict"],
    "window_rule": ["W-substitute", "W-strict"],
    "strict_undefined_action": ["exit", "hold"],
}
# Built with one value: no override can ask for another.
SINGLE = {
    "paper_gap_rule": ["as_exec"],
    "code_file_other_output": ["off"],
    "vol_window_rule": ["V-consecutive"],
    "signal_reading": ["text", "code"],  # of the file: `fixed` follows it
}


def _known_settings(spec):
    if spec["family"] == "nb":
        return ["target_R"]
    if spec["family"] == "code":
        return ["code_file_other_output"]
    names = ["equity_rule", "opening_gap_record", "lifetime_rule", "notrade_record"]
    if spec["family"] == "paper":
        names.append("paper_gap_rule")
    if spec["strategy"] == "B":
        names += ["pc_rule", "window_rule", "strict_undefined_action"]
        if spec["family"] == "exec":
            names.append("signal_reading")
        if spec["spec_id"].startswith("B2"):
            names.append("vol_window_rule")
    return names


def _check_settings(spec, where):
    settings = spec["settings"]
    _check_keys(settings, _known_settings(spec), where)
    for name, entry in settings.items():
        place = "%s.%s" % (where, name)
        # Only `note` may be left out (IC-94, "Keys"). What these keys say is not compared.
        _check_keys(entry, _ENTRY, place, optional=("note",))
        value = entry["value"]
        if name == "target_R":  # IC-06: taken from the file, and no alternative
            if value != "inf" and not _accepts(ABOVE_ZERO, value):
                _stop(place, value, "`inf` or " + ABOVE_ZERO)
        elif value not in SETTINGS.get(name, SINGLE.get(name)):
            _stop(place, value, SETTINGS.get(name, SINGLE.get(name)))
        _check_list(entry["defined_alternatives"], SETTINGS.get(name, []),
                    place + ".defined_alternatives")
        _check_one_state([value], entry, place)


# -- the margin scenarios and the cost model (-exec files) ---------------------

_LABELS = ("state", "decision", "defined_alternatives", "alternatives_state", "not_built")
MARGIN_SCENARIOS = ["M-1x", "M-maint-ref"]                 # SPEC §3
GRID = "Grid, at the levels of VAL §5"
COST_SCENARIOS = ["Gross", "Paper cost", "S1", "S2", GRID]  # SPEC §5.4


def _check_manifest_fields(spec, where):
    fields = spec["manifest_fields"]
    if spec["family"] != "exec":  # IC-94, "The block `manifest_fields`"
        if fields is not None:
            _stop(where, fields, "null in this file")
        return
    _check_keys(fields, ("margin_scenarios", "cost_model"), where)
    margin, place = fields["margin_scenarios"], where + ".margin_scenarios"
    _check_keys(margin, _LABELS + ("values", "cap_table"), place, optional=("note",))
    # IC-94, "A scenario in the other list": an implemented scenario may stand in
    # either list, and the cap table names those of both and no other.
    alternatives = margin["defined_alternatives"]
    _check_list(margin["values"], MARGIN_SCENARIOS, place + ".values")
    _check_list(alternatives, MARGIN_SCENARIOS, place + ".defined_alternatives")
    _check_one_state(margin["values"], margin, place)
    _check_keys(margin["cap_table"], margin["values"] + alternatives, place + ".cap_table")
    for scenario, caps in margin["cap_table"].items():  # the caps are taken
        if not (isinstance(caps, list) and len(caps) == 2
                and all(_accepts(ABOVE_ZERO, cap) for cap in caps)):
            _stop("%s.cap_table.%s" % (place, scenario), caps, "[long, short], each " + ABOVE_ZERO)
    cost, place = fields["cost_model"], where + ".cost_model"
    _check_keys(cost, _LABELS + ("value", "scenarios"), place, optional=("note",))
    if cost["value"] != "CM-bar":
        _stop(place, cost["value"], "CM-bar")
    _check_list(cost["scenarios"], COST_SCENARIOS, place + ".scenarios")
    _check_list(cost["defined_alternatives"], COST_SCENARIOS, place + ".defined_alternatives")
    _check_one_state([cost["value"]] + cost["scenarios"], cost, place)


# -- fixed -------------------------------------------------------------------

def _check_fixed(spec, where):
    fixed = spec["fixed"]
    if not isinstance(fixed, dict):
        _stop(where, fixed, "an object")
    known = _known(spec)
    _check_keys(fixed, known, where)
    for key, accepted in known.items():
        if not _accepts(accepted, fixed[key]):
            _stop("%s.%s" % (where, key), fixed[key], accepted)


def _accepts(accepted, value):
    if isinstance(accepted, list):  # the values the program was written for
        # The type too: 14.0 and True equal whole numbers in Python.
        return any(type(value) is type(one) and value == one for one in accepted)
    if accepted == COUNT:
        return type(value) is int and value > 0
    number = exact(value)
    return number is not None and (number > 0 if accepted == ABOVE_ZERO else number >= 0)


def _known(spec):
    if spec["strategy"] == "A":
        return _strategy_a(spec["family"])
    if spec["family"] == "code":
        return _code_file(spec["fixed"])
    return _strategy_b(spec)


def _strategy_a(family):
    known = {"A_0": ZERO_OR_MORE, "risk_fraction": ABOVE_ZERO}
    if family == "exec":
        # The caps and the costs are in the run (SPEC §3, §5.4).
        known.update(
            target_R=ABOVE_ZERO, tick=ABOVE_ZERO, target_test=["through by one tick"],
            entry_levels=[["E0", "E1", "E2"]], level_of_record=["E1"],
            stop_exit_of_record=["SX-next"])
        return known
    known.update(cap=ABOVE_ZERO, commission_per_share=ZERO_OR_MORE)
    if family == "nb":  # its target multiple is a setting
        known.update(target_test=["touch", "strictly through"],
                     bars_after_early_close=["kept", "removed"], arithmetic=_DOUBLES)
    else:
        known.update(target_R=ABOVE_ZERO, target_test=["touch", "through"],
                     slippage=["0"], entry_bar=["09:35"], exit_scan_from=["09:35"])
    return known


def _strategy_b(spec):
    """Paper and -exec files."""
    fixed, is_exec = spec["fixed"], spec["family"] == "exec"
    known = {"A_0": ZERO_OR_MORE, "window": COUNT,
             "position_rule": ["B0", "B1-paper", "B1-code"],
             "previous_close": ["raw", "less the cash dividend on the ex-dividend date"],
             "sizing": ["floor(A/Oday)"]}
    if is_exec:
        known.update(entry_levels=[["E0", "E1"]], level_of_record=["E1"])
        # §4.6, IC-94: `fixed` holds what the name of the reading stands for.
        if spec["settings"]["signal_reading"]["value"] == "text":
            known.update(position_rule=["B1-paper"], previous_close=["raw"])
        else:
            known.update(position_rule=["B1-code"], previous_close=[
                "less the cash dividend on the ex-dividend date"])
    else:
        known.update(commission_per_share=ZERO_OR_MORE, slippage_per_share=ZERO_OR_MORE,
                     fill=["close of the decision bar"])
    if spec["spec_id"].startswith("B2"):
        # §4.9, IC-94: V-consecutive is 14 returns, their variance has divisor 13.
        known.update(vol_target=ABOVE_ZERO, vol_returns=[14], vol_divisor=[13])
        # The text repeats the two numbers the program takes: they must agree.
        target = fixed.get("vol_target")
        if is_exec:
            known["sizing"] = ["floor(A*min(cap_d, %s/sd)/Oday), by side" % target]
        else:
            known["cap"] = ABOVE_ZERO
            known["sizing"] = ["floor(A*min(%s, %s/sd)/Oday)" % (fixed.get("cap"), target)]
    return known


# What each listing does by itself (SPEC §4.10).
_LISTINGS = {
    "Python": {
        "skip_test": "every sigma_open of the day is missing",
        "rounding": "half to even",
        "volatility": "14 returns, days k-15 to k-2 of the file, divisor 13"},
    "MATLAB": {
        "skip_test": "the first sigma_open of the day is missing",
        "rounding": "half away from zero",
        "volatility": "15 returns, days k-15 to k-1 of the file, divisor 14"},
}


def _code_file(fixed):
    known = {"A_0": ZERO_OR_MORE, "commission_per_share": ZERO_OR_MORE,
             "min_commission_per_order": ZERO_OR_MORE, "arithmetic": _DOUBLES,
             "position_rule": ["B1-code"], "listing": sorted(_LISTINGS),
             "sizing_type": ["full_notional", "vol_target"],
             "target_vol": ABOVE_ZERO, "max_leverage": ABOVE_ZERO}
    listing = fixed.get("listing")
    for key in ("skip_test", "rounding", "volatility"):
        known[key] = [_LISTINGS[listing][key]] if listing in _LISTINGS else []
    if fixed.get("sizing_type") != "vol_target":
        # Parameters of the listing that a full-notional run never reads.
        known.update(volatility=[None], target_vol=["0.02"], max_leverage=["4"])
    return known
