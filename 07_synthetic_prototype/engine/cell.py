"""Completeness of one evaluation (VAL 8.1, 8.5; IC-39)."""
import collections
import math


def figures(r, fre):
    """The seven figures of a series of daily net returns (VAL 8.1, IC-90)."""
    keys = ("total_return", "ann_return", "mean_ret", "mean_ret_252", "ann_vol", "sharpe",
            "max_drawdown")
    if not r:
        return dict.fromkeys(keys)
    mean = sum(r) / len(r)
    curve = peak = 1.0
    worst = 0.0
    for x in r:
        curve = curve + x if fre else curve * (1 + x)
        peak = max(peak, curve)
        worst = max(worst, (peak - curve) / peak)
    vol = sharpe = None
    if len(r) > 1:
        sd = math.sqrt(sum((x - mean) ** 2 for x in r) / (len(r) - 1))
        if sd > 0 and len(set(r)) > 1:
            vol, sharpe = sd * math.sqrt(252), mean / sd * math.sqrt(252)
    try:
        grown = None if fre or curve <= 0 else curve ** (252 / len(r)) - 1
    except OverflowError:                               # IC-90
        grown = None
    return dict(zip(keys, (curve - 1, grown, mean, mean * 252, vol, sharpe, worst)))


def cell(done, fre):
    """`done` holds (date, session, status, ret, flags) in order."""
    live = [x for x in done if x[2] != "warmup"]
    unpriced = [x for x in live if x[2] == "unpriced"]
    recovered = [x[0] for x in live if "recovered_second_source" in x[1].flags]
    out = {"class": "incomplete" if unpriced else
           "complete_recovered" if recovered else "complete",
           "n_sessions": len(live), "n_priced": len(live) - len(unpriced),
           "n_unpriced": len(unpriced), "n_warmup": len(done) - len(live),
           "unpriced_own": [x[0] for x in unpriced if x[1].own],
           "unpriced_equity_only": [x[0] for x in unpriced if not x[1].own],
           "equity_unknown_from": next(
               (x[0] for x in done if not x[1].equity_was_known), None),
           "recovered": recovered, "headline": None, "descriptive": None,
           "or_low": None, "or_high": None, "band_vwap": None,
           "flag_sessions": dict(sorted(collections.Counter(
               f for x in live for f in x[4]).items()))}
    if not live:                                        # IC-67
        out["class"] = None
        return out
    if not unpriced:
        out["headline"] = figures([float(x[3]) for x in live], fre)
        return out
    if fre:
        shown = [x for x in live if x[2] == "priced"]
    else:
        shown = live[:live.index(unpriced[0])]
    r = [float(x[3]) for x in shown]
    out["descriptive"] = dict(figures(r, fre), n=len(r), of=len(live))
    for name, pick in (("or_low", min), ("or_high", max)):
        if r:
            out[name] = figures([float(x[3]) if x[2] == "priced" else pick(r)
                                 for x in live], fre)
    return out
