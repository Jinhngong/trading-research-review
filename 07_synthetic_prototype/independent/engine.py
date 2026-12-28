"""run(data, run_spec): refusals, the session loop with account equity
(SPEC §0.3), and the output of INTERFACE §3."""

import copy
from collections import namedtuple
from fractions import Fraction

from .cell import build_cell
from .codefiles import run_code_file
from .config import LABEL, Refusal, build_config
from .market import InputError, Market
from .notebooks import run_notebook
from .record import number
from .strategy_a import StrategyA
from .strategy_b import StrategyB

SessionResult = namedtuple("SessionResult", "date status ret own known recovered")


def run(data, run_spec):
    """The one entry point.  Neither argument is modified."""
    try:
        config = build_config(run_spec)
    except Refusal as refusal:
        # AMBIGUOUS: (AMB-42) no passage says whether a refusal or a fault of the input (IC-80, IC-87) comes first; the refusals are tested before the data is loaded.
        return {"label": LABEL, "status": "refused", "refusal": refusal.reason,
                "settings": refusal.settings}
    market = Market(data, config.strategy)
    _check_dates(config, market)
    if config.family == "nb":
        parts = run_notebook(config, market)
    elif config.family == "code":
        parts = run_code_file(config, market)
    else:
        parts = _run_sessions(config, market)
    out = {"label": LABEL, "status": "completed", "spec_id": config.spec_id,
           "settings": dict(config.settings), "run": copy.deepcopy(config.run_as_given)}
    out.update(parts)
    return out


def _check_dates(config, market):
    """IC-87: history_start, first and last are calendar sessions in that order."""
    names = ["history_start", "first", "last"]
    if config.family in ("nb", "code"):
        # AMBIGUOUS: (AMB-41) IC-87 makes no exception, and INTERFACE §2 says notebook and code files ignore `first`; an ignored field is not tested, as in IC-79.
        names.remove("first")
    dates = [getattr(config, name) for name in names]
    if any(date not in market.close_of for date in dates) or dates != sorted(dates):
        raise InputError("%s: not calendar sessions in that order: %r" % (names, dates))


def _run_sessions(config, market):
    """Paper and -exec files.  Equity is known until the first session without
    a recorded return and unknown from the next one on (§0.3)."""
    strategy = (StrategyA if config.strategy == "A" else StrategyB)(config, market)
    fixed_equity = config.settings["equity_rule"] == "fre"
    commission = config.costs.c
    equity = Fraction(config.A_0)
    parts = {"sessions": [], "trades": [], "decisions": [], "orders": []}
    results = []
    for index, date in enumerate(market.dates):
        if not config.first <= date <= config.last:
            continue
        outcome = strategy.run_session(index, equity)
        status, net = _settle(outcome, equity, commission)
        equity_status = "unknown" if equity is None else "known"
        ret = None
        if status == "priced":
            ret = net / equity if net else Fraction(0)
        flags = outcome.all_flags()
        session = {
            "date": date, "status": status,
            "equity_status": equity_status,
            "A": number(equity), "net": number(net), "ret": number(ret),
            "flags": sorted(flags), "unpriced_context": sorted(outcome.contexts)}
        session.update(outcome.extra)
        parts["sessions"].append(session)
        parts["trades"].extend(
            trade.as_dict(commission, equity, status == "priced", strategy.with_r)
            for trade in outcome.trades)
        parts["decisions"].extend(outcome.decisions)
        parts["orders"].extend(dict(order, equity_status=equity_status)  # IC-85
                               for order in outcome.orders)
        results.append(SessionResult(
            date, status, ret, outcome.unpriced, equity is not None,
            "recovered_second_source" in flags))
        if not fixed_equity:
            equity = _next_equity(equity, status, net)
    parts["cell"] = build_cell(results, additive=fixed_equity)
    return parts


def _settle(outcome, equity, commission):
    """Status and net result of a session.  Rules 3 and 4 of §0.3 apply when
    equity is unknown: a zero only when no position was opened."""
    if outcome.warmup:
        return "warmup", None
    if equity is None and (outcome.unpriced or outcome.trades):
        outcome.flags.add("equity_unknown")  # IC-38
        return "unpriced", None
    if outcome.unpriced:
        return "unpriced", None
    return "priced", sum((trade.net(commission) for trade in outcome.trades),
                         Fraction(0))


def _next_equity(equity, status, net):
    """The state table of §0.3."""
    if equity is None or status == "unpriced":
        return None
    return equity if status == "warmup" else equity + net
