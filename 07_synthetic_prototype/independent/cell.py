"""Completeness class and figures of a run (VAL §8.1, §8.5, IC-11, IC-39,
IC-90)."""

from collections import Counter
from decimal import Decimal, localcontext

from .record import number

FIGURES = ("total_return", "ann_return", "mean_ret", "mean_ret_252", "ann_vol",
           "sharpe", "max_drawdown")
SESSIONS_PER_YEAR = 252


def build_cell(records, band_vwap, additive):
    """`records` are the session results in order: objects with `date`,
    `status`, `ret` (exact), `own` (unpriced for a reason of its own),
    `known` and `flags`.  `band_vwap` is the count of F-B4, or None in a file
    with another position rule.  `additive` is true in a `fre` run."""
    sample = [r for r in records if r.status != "warmup"]
    unpriced = [r for r in sample if r.status == "unpriced"]
    recovered = [r.date for r in records if "recovered_second_source" in r.flags]
    if not sample:
        name = None  # IC-67: no evaluated session, so no class and no headline
    elif unpriced:
        name = "incomplete"
    else:
        name = "complete_recovered" if recovered else "complete"
    cell = {
        "class": name,
        "n_sessions": len(sample),
        "n_priced": len(sample) - len(unpriced),
        "n_unpriced": len(unpriced),
        "n_warmup": len(records) - len(sample),
        "unpriced_own": [r.date for r in unpriced if r.own],
        "unpriced_equity_only": [r.date for r in unpriced if not r.own],
        "equity_unknown_from": next((r.date for r in records if not r.known), None),
        "recovered": recovered,
        "headline": None, "descriptive": None, "or_low": None, "or_high": None,
        "band_vwap": band_vwap,
        # IC-90: sessions, not trades or decisions; warm-up sessions left out.
        "flag_sessions": dict(sorted(Counter(
            flag for r in sample for flag in set(r.flags)).items())),
    }
    if not sample:
        return cell
    if not unpriced:
        cell["headline"] = figures([r.ret for r in sample], additive)
        return cell
    described = _described(sample, additive)
    cell["descriptive"] = dict(figures(described, additive), n=len(described),
                               of=len(sample))
    if described:  # IC-67: with no observed range both scenarios stay null
        for key, extreme in (("or_low", min(described)), ("or_high", max(described))):
            cell[key] = figures([r.ret if r.status == "priced" else extreme
                                 for r in sample], additive)
    return cell


def _described(sample, additive):
    """IC-39: the priced sessions before the first unpriced one; in a `fre`
    run every priced session."""
    if additive:
        return [r.ret for r in sample if r.status == "priced"]
    rets = []
    for r in sample:
        if r.status == "unpriced":
            break
        rets.append(r.ret)
    return rets


def figures(rets, additive):
    """The seven figures.  Sample deviation with divisor n − 1 (VAL §8.1)."""
    if not rets:
        return dict.fromkeys(FIGURES)  # IC-67
    with localcontext() as context:
        context.prec = 60
        series = [Decimal(ret.numerator) / Decimal(ret.denominator) for ret in rets]
        level = peak = Decimal(1)
        drawdown = Decimal(0)
        for ret in series:
            level = level + ret if additive else level * (1 + ret)
            peak = max(peak, level)
            # IC-67: a positive fraction of the running peak.
            drawdown = max(drawdown, 1 - level / peak)
        mean = sum(series) / len(series)
        volatility = sharpe = None
        if len(set(rets)) > 1:
            variance = sum((ret - mean) ** 2 for ret in series) / (len(series) - 1)
            deviation = variance.sqrt()
            scale = Decimal(SESSIONS_PER_YEAR).sqrt()
            volatility = float(deviation * scale)
            sharpe = float(mean / deviation * scale)
        growth = None  # IC-90: equity does not compound in a `fre` run
        if not additive and level > 0:
            # Too large for a double is null as well (IC-90): number() below.
            growth = level ** (Decimal(SESSIONS_PER_YEAR) / len(series)) - 1
        return {"total_return": float(level - 1),
                "ann_return": None if growth is None else number(float(growth)),
                "mean_ret": float(mean),
                "mean_ret_252": float(mean * SESSIONS_PER_YEAR),
                "ann_vol": volatility, "sharpe": sharpe,
                "max_drawdown": float(drawdown)}
