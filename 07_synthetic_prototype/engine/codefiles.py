"""The four Strategy B code files, literal (SPEC 4.10, IC-40 to IC-42). IEEE doubles.

Only the reconciliation table is written. What a session counts as anywhere else rests
on F-B12, which waits for the user's decision.
"""
import math
from decimal import ROUND_HALF_UP, Decimal

from .common import OPEN, VERIFIED, dbl, div, m2t, num
from .windows import observation, session_close

SAME = "idealised:same_print_as_decision"
L_INPUT = "literal, inputs unresolved"
L_EQUITY = "literal, equity from an unresolved session"
L_RESTART = "literal, equity restarted after a skipped row"
nan = float("nan")


class Listing:
    """What the first pass of either listing puts beside each row."""

    def __init__(self, cfg, tab):
        self.py = cfg.fixed["listing"] == "Python"
        self.days, self.rows = [], []
        for d in tab.raw_dates():
            if cfg.history_start <= d <= cfg.last:
                self.days.append(d)
                self.rows.append([(m, [dbl(x) for x in t[:4]], t[4])
                                  for m, (b, t) in sorted(tab.raw_day(d).items())])
        self.at = {}                        # minute -> list of day numbers, in order
        self.move = {}
        for k, rows in enumerate(self.rows):
            first_open = rows[0][1][0]
            for m, px, _ in rows:
                self.at.setdefault(m, []).append(k)
                self.move[k, m] = (abs(div(px[3], first_open) - 1) if k else nan)
        self.place = {m: {k: i for i, k in enumerate(v)} for m, v in self.at.items()}
        self.ret = [nan] + [div(self.rows[k][-1][1][3], self.rows[k - 1][-1][1][3]) - 1
                            for k in range(1, len(self.days))]

    def window(self, k, m):
        """Day numbers of the up to 14 earlier rows at this minute."""
        i = self.place[m][k]
        return self.at[m][max(0, i - 14):i]

    def sigma_open(self, k, m):
        w = self.window(k, m)
        held = [x for x in (self.move[j, m] for j in w) if not math.isnan(x)]
        if self.py:
            ok = len(held) >= 13
        else:
            ok = self.place[m][k] >= 14 and held
        return sum(held) / len(held) if ok else nan

    def returns_read(self, k):
        """0-based day numbers of the returns the volatility line reads, or None."""
        if self.py:
            return range(k - 15, k - 1) if k > 14 else None
        return range(k - 15, k) if k > 14 else None     # d = k + 1 > 15, d-15 to d-1

    def dvol(self, k):
        r = self.returns_read(k)
        if r is None:
            return nan
        x = [self.ret[j] for j in r]
        mean = sum(x) / len(x)
        return math.sqrt(sum((v - mean) ** 2 for v in x) / (len(x) - 1))

    def skipped(self, k):
        minutes = [m for m, _, _ in self.rows[k]]
        if self.py:
            return all(math.isnan(self.sigma_open(k, m)) for m in minutes)
        return math.isnan(self.sigma_open(k, minutes[0]))


def decision_rows(rows):
    """Positions of the rows at which a signal is read and has a later row."""
    return [i for i, (m, _, _) in enumerate(rows[:-1]) if (m - OPEN + 1) % 30 == 0]


def rounded(x, py):
    if not math.isfinite(x):
        return None
    if py:
        return round(x)                                 # half to even
    return int(Decimal(x).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def run_file(cfg, tab):
    ls = Listing(cfg, tab)
    b2 = cfg.fixed["sizing_type"] == "vol_target"
    A_0 = float(cfg.A_0)
    aum = [A_0] * len(ls.days)
    kind = ["not_in_loop"] + ["skipped"] * (len(ls.days) - 1)
    tainted = [False] * len(ls.days)
    restarted = [False] * len(ls.days)
    sessions, trades, decisions = {}, [], []
    incomplete = False                                  # IC-88: processed days only
    for k, d in enumerate(ls.days):
        rec = blank(d, kind[k])
        rec["aum"] = A_0
        if d in tab.close:
            sessions[d] = rec
        if k == 0:
            continue
        status = "resolved"
        if d in tab.close:
            status = input_status(cfg, tab, ls, k, b2)
            rec["literal_input_status"] = status
        if status == "unresolved":
            rec["flags"] = ["literal_input_unresolved"]
        vol = ls.dvol(k) if b2 else nan
        rec["spy_dvol"] = num(vol)
        if ls.skipped(k):
            restarted[k] = restarted[k - 1] or "processed" in kind[:k]
            continue
        kind[k] = "processed"
        incomplete = incomplete or status == "unresolved"
        prev = aum[k - 1]
        r = one_day(cfg, tab, ls, k, d, prev, vol, b2)
        aum[k] = prev + r["net"]
        tainted[k] = status == "unresolved" or tainted[k - 1]
        restarted[k] = restarted[k - 1]
        labels = [L_INPUT] * (status == "unresolved") + [L_EQUITY] * tainted[k - 1] + [
            L_RESTART] * restarted[k]
        rec.update(literal_row="processed", labels=sorted(labels), aum_read=num(prev),
                   literal_aum_source="written" if kind[k - 1] == "processed"
                   else "unwritten", ret=num(div(r["net"], prev)), aum=num(aum[k]),
                   **{x: num(r[x]) for x in ("shares", "orders", "gross", "commission",
                                             "net", "prev_close_adjusted", "Oday")})
        trades += r["trades"]
        decisions += r["decisions"]
    out = []
    for d in tab.cal:
        if cfg.history_start <= d <= cfg.last:
            if d not in sessions:
                sessions[d] = blank(d, "absent")
                sessions[d]["literal_input_status"] = "resolved" if all(
                    tab.gap_class(d, m) in VERIFIED
                    for m in range(OPEN, tab.close[d])) else "unresolved"
            out.append(sessions[d])
    return out, trades, decisions, "incomplete" if incomplete else None


def blank(d, row):
    rec = dict.fromkeys(("date", "literal_row", "literal_input_status",
                         "literal_aum_source", "aum_read", "shares", "orders", "gross",
                         "commission", "net", "ret", "aum", "spy_dvol",
                         "prev_close_adjusted", "Oday"))
    rec.update(date=d, literal_row=row, labels=[], flags=[])
    return rec


def one_day(cfg, tab, ls, k, d, prev, vol, b2):
    """The second pass of the listing for one processed day."""
    rows = ls.rows[k]
    close = [px[3] for _, px, _ in rows]
    amount = tab.dividends.get(d)
    pc = ls.rows[k - 1][-1][1][3] - (float(amount) if amount is not None else 0.0)
    o = rows[0][1][0]
    lever = 1.0
    if b2:
        cap, target = float(cfg.fixed["max_leverage"]), float(cfg.fixed["target_vol"])
        lever = cap if math.isnan(vol) else min(div(target, vol), cap)
    shares = rounded(div(prev, o) * lever if b2 else div(prev, o), ls.py)
    tpv = v = 0.0
    signal, decisions, at = {}, [], set(decision_rows(rows))
    for i, (m, px, vol_i) in enumerate(rows):
        tpv += (px[1] + px[2] + px[3]) / 3 * vol_i
        v += vol_i
        if i not in at:
            continue
        vwap, s = tpv / v, ls.sigma_open(k, m)
        UB, LB = max(o, pc) * (1 + s), min(o, pc) * (1 - s)
        p = close[i]
        signal[i] = 1 if p > UB and p > vwap else -1 if p < LB and p < vwap else 0
        decisions.append({"date": d, "tau": m2t(m + 1), "p": num(p), "sigma": num(s),
                          "UB": num(UB), "LB": num(LB), "vwap": num(vwap),
                          "signal": signal[i]})
    exposure, now = [], 0                               # lagged one row
    for i in range(len(rows)):
        exposure.append(now)
        now = signal.get(i, now)
    changes = [abs(b - a) for a, b in zip(exposure, exposure[1:] + [0])]
    orders = sum(changes)
    pts = sum(exposure[i] * (close[i] - close[i - 1]) for i in range(1, len(rows))
              if exposure[i])
    n = nan if shares is None else shares
    fee = max(float(cfg.fixed["min_commission_per_order"]),
              float(cfg.fixed["commission_per_share"]) * n)
    gross, commission = pts * n, orders * fee
    return {"shares": shares, "orders": orders, "gross": gross, "commission": commission,
            "net": gross - commission, "prev_close_adjusted": pc, "Oday": o,
            "decisions": decisions,
            "trades": trade_list(d, rows, signal, shares, fee)}


def trade_list(d, rows, signal, shares, fee):
    out, pos = [], 0
    last = len(rows) - 1
    for i in sorted(signal) + [last]:
        want = signal.get(i, 0) if i != last else 0
        if want == pos:
            continue
        m, px, _ = rows[i]
        if pos:
            t = out[-1]
            t.update(exit_bar=m2t(m), exit_ref=num(px[3]), exit_price=num(px[3]),
                     exit_class=SAME, exit_type="scheduled" if i == last else "signal")
            rps = pos * (px[3] - t["entry_ref"])
            t["result_per_share"] = num(rps)
            t["net"] = None if shares is None else num(shares * rps - 2 * fee)
        if want:
            out.append(dict(
                dict.fromkeys(("stop", "target", "stop_exit_ref", "R_real", "R_budget",
                               "R_stop", "adv_exit_ref", "adv_exit_price", "adv_net",
                               "account_risk", "entry_participation", "exit_participation")),
                date=d, side=want, shares=shares, entry_bar=m2t(m), entry_ref=px[3],
                entry_price=px[3], entry_class=SAME, flags=[]))
        pos = want
    return out


def input_status(cfg, tab, ls, k, b2):
    """IC-41: the status of everything the literal calculation used or passed over."""
    d = ls.days[k]
    first = tab.bar(d, OPEN)
    if first is not None and not (tab.open_ok(first) and tab.close_ok(first)):
        return "unresolved"
    for m in range(OPEN, tab.close[d]):
        if tab.bar(d, m) is None and tab.gap_class(d, m) not in VERIFIED:
            return "unresolved"
    for m, (b, _) in tab.raw_day(d).items():            # rows after an early close too
        if m >= tab.close[d] and (any(p is None or p <= 0 for p in b[:4]) or
                                  not b.l <= b.c <= b.h):
            return "unresolved"
    if d in tab.dividends and tab.dividends[d] is None:
        return "unresolved"
    t = tab.idx[d]
    lo = next(i for i, x in enumerate(tab.cal) if x >= cfg.history_start)
    if t > lo and session_close(tab, tab.cal[t - 1]).kind == "unknown":
        return "unresolved"
    rows = ls.rows[k]
    for i in decision_rows(rows):
        m = rows[i][0]
        w = ls.window(k, m)
        if w:
            for s in between(tab, ls.days[w[0]], d, lo):
                if observation(tab, s, m)[0] == "unknown":
                    return "unresolved"
    r = ls.returns_read(k) if b2 else None
    if r is not None:
        oldest, newest = max(0, r[0] - 1), r[-1]
        for s in between(tab, ls.days[oldest], None, lo):
            if s <= ls.days[newest] and session_close(tab, s).kind == "unknown":
                return "unresolved"
    return "resolved"


def between(tab, a, b, lo):
    """Calendar sessions from date a up to, and not including, date b."""
    return [s for s in tab.cal[lo:] if s >= a and (b is None or s < b)]
