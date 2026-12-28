"""Compact fixture format and its expansion.

Prototype, provisional configuration. Synthetic data only.

This module holds no trading rule. It turns a compact description of synthetic
one-minute bars into the input data set of schemas/INTERFACE.md section 1.

A compact input:

    {"calendar": [["2099-01-05", "16:00"], ...],
     "templates": {"flat": {"segments": [["09:30", "15:59", "100.00", 1000]]}},
     "days": {"*": {"use": "flat"},
              "2099-01-06": {"use": "flat",
                             "segments": [["10:00", "15:59", "101.00", 1000]],
                             "bars": {"09:34": ["100", "101", "99", "100.5", 1000]},
                             "omit": ["09:36", "11:00-11:29"]}},
     "gaps": [["2099-01-06", "09:36", "G-halt"],
              ["2099-01-06", "11:00-11:29", "G-notrade"]],
     "halts": [...], "dividends": [...], "ssr": [...],
     "second": {"adjusted": false, "convention_proof": true, "days": {...}}}

A segment is a run of flat bars: open = high = low = close = the price given.
Order of application for one day: the template's segments, the day's segments, the
template's bars, the day's bars, then every "omit". The entry "*" is used for each
calendar date that has no entry of its own. A date in "days" that is not in the
calendar is allowed: the vendor may deliver it. A date set to null has no rows.
"""
import datetime as _dt


def t2m(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def m2t(m):
    return "%02d:%02d" % (m // 60, m % 60)


def span(s):
    """'10:00' or '10:00-10:29' -> list of 'HH:MM'."""
    if "-" in s:
        a, b = s.split("-")
        return [m2t(x) for x in range(t2m(a), t2m(b) + 1)]
    return [s]


def calendar(start, n, early=None, skip=()):
    """n weekday sessions from `start`, leaving out the dates in `skip`."""
    early = early or {}
    d = _dt.date.fromisoformat(start)
    out = []
    while len(out) < n:
        iso = d.isoformat()
        if d.weekday() < 5 and iso not in skip:
            out.append([iso, early.get(iso, "16:00")])
        d += _dt.timedelta(days=1)
    return out


def _day_rows(date, day, templates):
    tpl = templates.get(day["use"], None) if "use" in day else {}
    if tpl is None:
        raise ValueError("unknown template %r" % day["use"])
    extra = set(day) - {"use", "segments", "bars", "omit"}
    if extra:
        raise ValueError("unknown key in day %s: %s" % (date, sorted(extra)))
    bars = {}
    for src in (tpl, day):
        for a, b, px, vol in src.get("segments", []):
            for m in range(t2m(a), t2m(b) + 1):
                bars[m2t(m)] = [px, px, px, px, vol]
    for src in (tpl, day):
        for t, row in src.get("bars", {}).items():
            if len(row) != 5:
                raise ValueError("bar %s %s needs five values" % (date, t))
            bars[t] = list(row)
    for src in (tpl, day):
        for s in src.get("omit", []):
            for t in span(s):
                bars.pop(t, None)
    for t, row in bars.items():
        for p in row[:4]:
            if not isinstance(p, str):
                raise ValueError("price must be a string: %s %s %r" % (date, t, p))
    return [[date, t] + bars[t] for t in sorted(bars)]


def _rows(days, templates, cal):
    rows = []
    dates = sorted({c[0] for c in cal if "*" in days} | (set(days) - {"*"}))
    for d in dates:
        day = days[d] if d in days else days["*"]
        if day is None:
            continue
        rows += _day_rows(d, day, templates)
    return rows


def expand(c):
    """Compact input -> expanded input (schemas/INTERFACE.md section 1)."""
    extra = set(c) - {"calendar", "templates", "days", "gaps", "halts",
                      "dividends", "ssr", "second"}
    if extra:
        raise ValueError("unknown input key: %s" % sorted(extra))
    tpl = c.get("templates", {})
    out = {"calendar": [list(x) for x in c["calendar"]],
           "primary": _rows(c["days"], tpl, c["calendar"]),
           "second": None, "gaps": [], "halts": list(c.get("halts", [])),
           "dividends": list(c.get("dividends", [])),
           "ssr": list(c.get("ssr", []))}
    for d, s, k in c.get("gaps", []):
        out["gaps"] += [[d, t, k] for t in span(s)]
    s = c.get("second")
    if s:
        out["second"] = {"adjusted": s["adjusted"],
                         "convention_proof": s["convention_proof"],
                         "rows": _rows(s["days"], tpl, c["calendar"])}
    have = {(r[0], r[1]) for r in out["primary"]}
    for d, t, _ in out["gaps"]:
        if (d, t) in have:
            raise ValueError("gap class given for a bar that exists: %s %s" % (d, t))
    return out


def run_entry(specs, run, expect, why):
    """One entry of `runs` in a fixture file. A builder writes test inputs (IC-89) under
    the key "test" of its run; they are stored beside the run and never inside it."""
    run = dict(run)
    test = run.pop("test", None)
    e = {"specs": specs, "run": run, "expect": expect, "why": why}
    return e if test is None else dict(e, test_inputs=test)


def full_run(case, run):
    """Fill the parts of a run that a fixture may leave out."""
    cal = case["input"]["calendar"]
    r = {"overrides": {}, "history_start": cal[0][0], "first": cal[0][0],
         "last": cal[-1][0], "entry_level": None, "delays": None,
         "lambda_stop": None, "cost": None, "margin": None}
    r.update(run)
    return r
