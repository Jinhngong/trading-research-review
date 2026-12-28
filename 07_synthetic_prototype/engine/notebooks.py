"""A-nb2025 and A-nb2026, as coded (SPEC 1.3, IC-04 to IC-06). IEEE doubles.

Rows are the rows present. Nothing here knows why a row is missing.
"""
import math

from .common import OPEN, dbl, div, m2t, num

IDEAL = "idealised:zero_latency_next_print"
K = 5                                       # rows in the opening range


def run_file(cfg, tab):
    keep_all = cfg.fixed["bars_after_early_close"] == "kept"
    days = {}
    for d in tab.raw_dates():
        if cfg.history_start <= d <= cfg.last:
            rows = [(m, b, [dbl(x) for x in t[:4]])
                    for m, (b, t) in sorted(tab.raw_day(d).items())
                    if keep_all or d not in tab.close or m < tab.close[d]]
            if rows:
                days[d] = rows
    A = float(cfg.A_0)
    cfg.fee = float(cfg.fixed["commission_per_share"])
    records, trades = {}, []
    for i, (d, rows) in enumerate(days.items()):
        rec = {"date": d, "A": None if i == 0 else A, "net": None, "ret": None,
               "aum": A, "flags": [], "direction": None, "stop_ratio": None,
               "row": "first" if i == 0 else "processed"}
        records[d] = rec
        if i == 0:
            continue
        rec.update(net=0, ret=0)
        t = one_day(cfg, d, rows, A, rec)
        if t:
            aum = A + t["shares"] * t.pop("_pnl") - t["shares"] * cfg.fee * 2
            t["net"] = num(aum - A)
            rec.update(net=num(aum - A), ret=num((aum - A) / A), aum=num(aum))
            trades.append(t)
            A = aum
    out = []
    for d in tab.cal:
        if cfg.history_start <= d <= cfg.last:
            out.append(records.get(d) or {
                "date": d, "A": None, "net": None, "ret": None, "aum": None,
                "flags": [], "direction": None, "stop_ratio": None, "row": "absent"})
    return out, trades


def one_day(cfg, d, rows, A, rec):
    flags = set()

    def read(some):
        if any(b.recovered for _, b, _ in some):
            flags.add("recovered_second_source")
            rec["flags"] = sorted(flags)
    if len(rows) <= K:
        read(rows)
        return None
    read(rows[:K + 1])
    px = [r[2] for r in rows]
    move = px[K - 1][3] - px[0][0]
    side = 0 if move == 0 else 1 if move > 0 else -1 if move < 0 else None
    rec["direction"] = side
    entry = px[K][0]
    if side not in (1, -1):
        return None
    edge = [r[2] if side == 1 else r[1] for r in px[:K]]
    if any(math.isnan(x) for x in edge + [entry]):
        return None
    stop = abs(div(min(edge) if side == 1 else max(edge), entry) - 1)
    rec["stop_ratio"] = stop
    if stop == 0:
        return None
    size = min(div(A * float(cfg.fixed["risk_fraction"]), entry * stop),
               div(float(cfg.fixed["cap"]) * A, entry))
    if not math.isfinite(size):                         # IC-69
        return None
    shares = math.floor(size)
    if shares == 0:
        return None
    R = float(cfg.target_R)
    touch = cfg.fixed["target_test"] == "touch"
    if side == 1:
        S = entry * (1 - stop)
        T = entry * (1 + R * stop) if math.isfinite(R) else math.inf
        stopped = [r[2] <= S for r in px[K:]]
        hit = [r[1] >= T if touch else r[1] > T for r in px[K:]]
    else:
        S = entry * (1 + stop)
        T = entry * (1 - R * stop) if math.isfinite(R) else 0
        stopped = [r[1] >= S for r in px[K:]]
        hit = [r[2] <= T if touch else r[2] < T for r in px[K:]]
    i_s = stopped.index(True) if True in stopped else None
    i_t = hit.index(True) if True in hit else None
    t_flags = set()
    if i_t is not None and (i_s is None or i_t < i_s):
        i, kind, how = i_t, "target", None
        o = px[K + i][0]
        ref = max(T, o) if side == 1 else min(T, o)
    elif i_s is not None:
        i, kind = i_s, "stop"
        o = px[K + i][0]
        ref = min(S, o) if side == 1 else max(S, o)
        how = "gap_open" if side * (o - S) < 0 else "resting_level"
        if i_t == i_s:
            t_flags.add("ambiguous_bar")
    else:
        i, kind, how = len(px) - K - 1, "scheduled", None
        ref = px[-1][3]
    read(rows[K:K + i + 1])
    pnl = ref - entry if side == 1 else entry - ref
    rec["flags"] = sorted(flags | t_flags)
    return {"date": d, "side": side, "shares": shares, "entry_bar": m2t(rows[K][0]),
            "entry_ref": entry, "entry_price": entry, "entry_class": IDEAL,
            "stop": S, "target": T if math.isfinite(R) else None,
            "exit_bar": m2t(rows[K + i][0]), "exit_ref": num(ref),
            "exit_price": num(ref), "exit_class": IDEAL, "exit_type": kind,
            "stop_exit_ref": how, "result_per_share": num(pnl - cfg.fee * 2),
            "net": None, "R_real": None, "R_budget": None, "R_stop": None,
            "adv_exit_ref": None, "adv_exit_price": None, "adv_net": None,
            "account_risk": None, "entry_participation": None, "exit_participation": None,
            "flags": sorted(t_flags), "_pnl": pnl}
