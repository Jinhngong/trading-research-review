"""Random synthetic sessions for the larger comparison and the causality tests.

Prototype, provisional configuration. The prices are a seeded random walk. They imitate
no instrument and no period, and nothing computed from them is a research result.
"""
import random

from fixture_format import calendar, m2t, t2m

OPEN = 570


def _cents(x):
    x = max(1, int(round(x)))
    return "%d.%02d" % (x // 100, x % 100)


def _session(rnd, start, close, vol, trend, opening_kick):
    """One session of bars in whole cents: {minute: [o, h, l, c, v]}."""
    bars, px = {}, start
    for m in range(OPEN, close):
        o = px + rnd.choice([0, 0, 0, 1, -1])
        step = rnd.gauss(trend, vol)
        if m < OPEN + 5:
            step += opening_kick / 5.0
        c = o + step
        hi = max(o, c) + abs(rnd.gauss(0, vol / 2))
        lo = min(o, c) - abs(rnd.gauss(0, vol / 2))
        o, c, hi, lo = [max(100, int(round(x))) for x in (o, c, hi, lo)]
        hi, lo = max(hi, o, c), min(lo, o, c)
        bars[m] = [o, hi, lo, c, rnd.randint(1, 50) * 100]
        px = c
    return bars, px


def dataset(seed, n=45, trouble="mixed"):
    """An expanded input data set (schemas/INTERFACE.md section 1).

    trouble: "none", "verified" (halts and no-trade minutes only) or "mixed"."""
    rnd = random.Random(seed)
    cal = calendar("2099-01-05", n)
    early = set(rnd.sample(range(5, n), 2)) if trouble != "none" else set()
    for i in early:
        cal[i][1] = "13:00"
    data = {"calendar": cal, "primary": [], "second": None, "gaps": [], "halts": [],
            "dividends": [], "ssr": []}
    second = []
    px = 10000 + rnd.randint(-3000, 5000)
    for i, (d, close) in enumerate(cal):
        end = t2m(close)
        gap = rnd.gauss(0, 60)
        vol = rnd.choice([4, 8, 15])
        trend = rnd.choice([0, 0, 0.6, -0.6, 1.2, -1.2])
        bars, px = _session(rnd, px + gap, end, vol, trend, rnd.choice([0, 40, -40, 90, -90]))
        full = {m: list(b) for m, b in bars.items()}
        if i in early and rnd.random() < 0.5:           # bars after an early close
            extra, _ = _session(rnd, px, end + 20, vol, 0, 0)
            bars.update({m: b for m, b in extra.items() if m >= end})
        if trouble != "none":
            _damage(rnd, data, d, bars, end, trouble)
        for m in sorted(bars):
            o, h, l, c, v = bars[m]
            data["primary"].append([d, m2t(m)] + [_cents(x) for x in (o, h, l, c)] + [v])
        for m in sorted(full):
            o, h, l, c, v = full[m]
            second.append([d, m2t(m)] + [_cents(x) for x in (o, h, l, c)] + [v])
        if rnd.random() < 0.06:
            data["dividends"].append({"ex_date": d, "amount": rnd.choice(["0.35", "1.10"])
                                      if trouble != "mixed" or rnd.random() < 0.8 else None})
        if rnd.random() < 0.1:
            data["ssr"].append({"date": d, "carried": True} if rnd.random() < 0.5 else
                               {"date": d, "time": rnd.choice(["09:33:10", "10:20:00"])})
    if trouble == "mixed" and rnd.random() < 0.4:
        held = {d for d, _ in cal if rnd.random() < 0.5}
        data["second"] = {"adjusted": rnd.random() < 0.2,
                          "convention_proof": rnd.random() < 0.8,
                          "rows": [r for r in second if r[0] in held]}
        _unreadable(seed, data["second"])
    return data


def _drop(data, d, bars, minutes, kind):
    for m in minutes:
        if m in bars:
            del bars[m]
            if kind:
                data["gaps"].append([d, m2t(m), kind])


SPOTS = [570, 571, 574, 575, 576, 577, 599, 600, 601, 629, 630, 631, 689, 719, 720, 721,
         749, 750, 751, 779, 809, 839, 840, 841, 899, 929, 930, 931]


def _damage(rnd, data, d, bars, end, trouble):
    r = rnd.random()
    if r < 0.10:                                        # a halt with its record
        a = rnd.choice(SPOTS)
        n = rnd.choice([1, 5, 16, 45])
        a, b = min(a, end - 1), min(min(a, end - 1) + n, end)
        s0 = rnd.choice([0, 0, 0, 30])
        stop = None if b == end else "%s:%02d" % (m2t(b), rnd.choice([0, 0, 20]))
        first = a if s0 == 0 else a + 1
        data["halts"].append({"date": d, "start": "%s:%02d" % (m2t(a), s0), "end": stop})
        if first < b:
            _drop(data, d, bars, range(first, b), "G-halt")
    elif r < 0.22:                                      # verified minutes with no trade
        for _ in range(rnd.randint(1, 4)):
            a = rnd.choice(SPOTS + [end - 1, end - 2])
            _drop(data, d, bars, range(a, min(a + rnd.choice([1, 1, 2, 33]), end)),
                  "G-notrade")
    elif r < 0.27 and trouble == "mixed":               # a data gap, sometimes unclassed
        a = rnd.choice(SPOTS + [end - 1])
        _drop(data, d, bars, range(a, min(a + rnd.choice([1, 3]), end)),
              rnd.choice(["G-data", None]))
    elif r < 0.29 and trouble == "mixed":               # an invalid close
        m = rnd.choice([x for x in SPOTS + [end - 1] if x in bars])
        o, h, l, c, v = bars[m]
        bars[m] = [o, h, l, h + 500, v]
    elif r < 0.30:                                      # a whole session with no print
        _drop(data, d, bars, list(range(OPEN, end)), "G-notrade")
        bars.clear()


# ---- rare events -------------------------------------------------------------
def rare_dataset(seed, n=45):
    """Sessions built to hit what a random walk almost never does: ties, flat sessions,
    gaps that run to the close, gaps on neighbouring days, minutes inside a halt record
    under another class, a second source that contradicts the gap table, bars of that
    source that are themselves invalid (IC-92), price jumps,
    invalid opens, and rows on a day the calendar does not have."""
    rnd = random.Random("rare%d" % seed)
    spoil = random.Random("second%d" % seed)            # its own stream: the rest is as before
    cal = calendar("2099-01-05", n)
    for i in rnd.sample(range(3, n), rnd.choice([0, 1, 4])):
        cal[i][1] = "13:00"
    data = {"calendar": cal, "primary": [], "second": None, "gaps": [], "halts": [],
            "dividends": [], "ssr": []}
    second, flat_until = [], rnd.choice([0, 0, 0, 18, 24])
    damage = rnd.choice([0, 0.1, 0.25, 0.5])
    start = rnd.choice([0, 16, 22])                     # clean history before the damage
    px = 10000 + rnd.randint(-3000, 5000)
    for i, (d, close) in enumerate(cal):
        end = t2m(close)
        if i < flat_until or rnd.random() < 0.05:
            bars = {m: [px, px, px, px, 100] for m in range(OPEN, end)}
        else:
            bars, px = _rare_session(rnd, px + rnd.choice([0, 0, 5, -20, 60]), end)
        full = {m: list(b) for m, b in bars.items()}
        if i >= start:
            for _ in range(rnd.choice([1, 1, 2])):
                if rnd.random() < damage:
                    _rare_damage(rnd, data, d, bars, end)
        spare = {m: ([x + 1 for x in b[:4]] + [b[4]] if rnd.random() < 0.02
                     else b) for m, b in full.items()}
        _spoil(spoil, spare, bars, end)
        _write(data["primary"], d, bars)
        _write(second, d, spare)
        if rnd.random() < 0.08:
            data["dividends"].append({"ex_date": d,
                                      "amount": rnd.choice(["0.35", "2.00", None])})
        if rnd.random() < 0.15:
            data["ssr"].append({"date": d, "carried": True} if rnd.random() < 0.3 else
                               {"date": d, "time": rnd.choice(
                                   ["09:34:59", "09:35:00", "09:35:01", "09:36:00"])})
    if rnd.random() < 0.7:
        held = {d for d, _ in cal if rnd.random() < 0.6}
        data["second"] = {"adjusted": rnd.random() < 0.2,
                          "convention_proof": rnd.random() < 0.8,
                          "rows": [r for r in second if r[0] in held]}
        _unreadable(seed, data["second"])
    if rnd.random() < 0.3:                              # a Saturday (IC-70)
        extra, _ = _rare_session(rnd, px, OPEN + 120)
        _write(data["primary"], "2099-01-31", extra)
        data["primary"].sort(key=lambda r: (r[0], r[1]))
    return data


def _write(out, d, bars):
    for m in sorted(bars):
        o, h, l, c, v = bars[m]
        out.append([d, m2t(m)] + [_cents(x) for x in (o, h, l, c)] + [v])


def _rare_session(rnd, start, end):
    """A narrow opening range, then coarse steps: stops, targets and both in one bar."""
    grid = rnd.choice([1, 5, 25])
    wide = rnd.choice([5, 20, 60])
    bars, px = {}, start
    for m in range(OPEN, end):
        w = 2 if m < OPEN + 5 else wide
        o = px + (rnd.choice([0, 0, 0, w, -w]) if m >= OPEN + 5 else 0)
        c = o + rnd.choice([0, 1, -1, 2, -2]) * w // 2
        hi, lo = max(o, c) + rnd.choice([0, 0, w]), min(o, c) - rnd.choice([0, 0, w])
        if m > OPEN + 5 and rnd.random() < 0.001:       # a jump
            c = int(c * rnd.choice([0.8, 0.95, 1.05, 1.2]))
        o, c, hi, lo = [max(500, int(x) // grid * grid) for x in (o, c, hi, lo)]
        bars[m] = [o, max(hi, o, c), min(lo, o, c), c, rnd.randint(1, 50) * 100]
        px = c
    return bars, px


def _unreadable(seed, second):
    """Invalid volumes in a second source that cannot be used (IC-63). Neither program may
    read them. In a source that can be used they would stop every run (IC-80)."""
    rnd = random.Random("volume%d" % seed)              # its own stream: the rest is as before
    if (second["adjusted"] or not second["convention_proof"]) and rnd.random() < 0.7:
        for r in rnd.sample(second["rows"], min(len(second["rows"]), rnd.choice([1, 5, 50]))):
            r[6] = rnd.choice([0, -100, True, 1000.0, 1000.5, "1000", None])


def _spoil(rnd, spare, bars, end):
    """Bars of the second source that are themselves invalid, most of them at minutes where
    the primary source has no bar or another one, where the second source would be used."""
    if rnd.random() < 0.3:
        return
    for m in (OPEN, end - 1):                           # sometimes both sources are invalid
        if m in bars and rnd.random() < 0.04:
            o, h, l, c, v = bars[m]
            bars[m] = rnd.choice([[o, h, l, h + 300, v], [h + 300, h, l, c, v]])
    needed = [m for m in spare if m not in bars or bars[m][:4] != spare[m][:4]]
    some = rnd.sample(needed, min(len(needed), rnd.choice([1, 3, 40])))
    lost = {m for m in spare if m not in bars and rnd.random() < 0.5}   # evidence, no repair
    for m in sorted({OPEN, end - 1} | set(some) | lost):
        if m in spare and rnd.random() < 0.6:
            o, h, l, c, v = spare[m]
            spare[m] = rnd.choice([[o, h, l, h + 300, v], [o, h, l, l - 100, v],
                                   [h + 300, h, l, c, v], [l - 100, h, l, c, v],
                                   [o, h, 0, c, v]])


def _rare_damage(rnd, data, d, bars, end):
    r = rnd.random()
    spot = rnd.choice([s for s in SPOTS if s < end] + [end - 31, end - 30, end - 1])
    upto = rnd.choice([spot + 1, spot + 2, spot + 31, end, end])
    minutes = range(spot, min(upto, end))
    if r < 0.35:
        _drop(data, d, bars, minutes, "G-notrade")
    elif r < 0.65:                                      # a halt, some minutes misfiled
        b = min(upto, end)
        data["halts"].append({"date": d, "start": m2t(spot) + ":00",
                              "end": None if b == end and rnd.random() < 0.7
                              else m2t(b) + ":00"})
        for m in minutes:
            _drop(data, d, bars, [m], "G-halt" if rnd.random() < 0.97
                  else rnd.choice(["G-data", "G-notrade", None]))
    elif r < 0.75:
        _drop(data, d, bars, minutes, rnd.choice(["G-data", None]))
    elif r < 0.85:                                      # verified, then a data gap
        _drop(data, d, bars, minutes, "G-notrade")
        after = [m for m in range(spot, min(spot + 40, end)) if m in bars]
        if after:
            _drop(data, d, bars, [after[0]], "G-data")
    elif spot in bars:
        o, h, l, c, v = bars[spot]
        bars[spot] = rnd.choice([[o, h, l, h + 300, v], [h + 300, h, l, c, v],
                                 [o, h, l, l - 100, v]])


# ---- gaps that end a bar or two before a boundary -----------------------------------
def boundary_dataset(seed, n=30):
    """Sound sessions with one long gap a day, from a minute in which an order looks for its
    bar to a minute next to a boundary: the last bar, the one before it, the bar the next
    decision reads, or the close. Neither other generator reaches a fill in the last bar."""
    rnd = random.Random("boundary%d" % seed)
    data = dataset(20000 + seed, n=n, trouble="none")
    out = dict(data, gaps=list(data["gaps"]), halts=list(data["halts"]))
    gone = set()
    for d, close in data["calendar"][rnd.choice([6, 15, 15]):]:
        if rnd.random() < 0.3:
            continue
        end, tau = t2m(close), 600 + 30 * rnd.randrange(0, 7)
        start = rnd.choice([575, 576, 577, tau - 1, tau, tau + 1, tau + 2])
        after = 600 + 30 * ((start - 600) // 30 + 1)        # the next decision
        upto = rnd.choice([end - 1, end - 1, end - 2, after - 1, after - 2, end])
        if upto <= start:
            continue
        kinds = dict.fromkeys(range(start, upto), rnd.choice(["G-notrade", "G-notrade",
                                                              "G-halt"]))
        r = rnd.random()
        if r < 0.15 and upto - start > 3:                   # a halt, then no trade
            mid = rnd.randrange(start + 1, upto)
            kinds.update(dict.fromkeys(range(start, mid), "G-halt"))
            kinds.update(dict.fromkeys(range(mid, upto), "G-notrade"))
        elif r < 0.25:                                      # one minute that is not verified
            kinds[rnd.randrange(start, upto)] = rnd.choice(["G-data", None])
        halted = [m for m, k in kinds.items() if k == "G-halt"]
        if halted:
            out["halts"].append({"date": d, "start": m2t(min(halted)) + ":00",
                                 "end": None if upto == end and rnd.random() < 0.5
                                 else m2t(max(halted) + 1) + ":00"})
        gone |= {(d, m2t(m)) for m in kinds}
        out["gaps"] += [[d, m2t(m), k] for m, k in sorted(kinds.items()) if k]
    out["primary"] = [r for r in data["primary"] if (r[0], r[1]) not in gone]
    return out
