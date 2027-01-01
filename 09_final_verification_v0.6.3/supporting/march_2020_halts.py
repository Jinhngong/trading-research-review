"""What both programs record on a day with one of the market-wide halts of March 2020.

Prototype, provisional configuration. SYNTHETIC PRICES ONLY: the halt times are the official
ones (SEC release 34-92428, pp.6-8), the prices and the choice of which bars exist are invented.
It says what the rules do with a given set of bars. It does not say which bars a vendor has.

Run from anywhere: python3 march_2020_halts.py
"""
import copy, json, os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "07_synthetic_prototype")
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]
os.chdir(ROOT)
sys.dont_write_bytecode = True
import fixture_format as ff
from engine import run as engine
from independent import run as second

T = "2099-01-06"
BASE = json.load(open("fixtures/A/A-30.json"))["cases"][0]
D = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
BAR = ["100.90", "101.00", "100.80", "100.95", 1000]
HALT = {"9 March": ("09:34:13", "09:49:13"), "12 March": ("09:35:44", "09:50:44"),
        "16 March": ("09:30:01", "09:45:01"), "18 March": ("12:56:17", "13:11:17")}
FULL = {"9 March": "09:35-09:48", "12 March": "09:36-09:49", "16 March": "09:31-09:44", "18 March": "12:57-13:10"}
FILES = [("A1-paper.touch", None), ("A2-paper.through", None), ("A1-exec", "E0"), ("A1-exec", "E1"), ("A1-exec", "E2"), ("A2-exec", "E1")]


def case(day, missing=(), end=None, bars=None, whole=None):
    """missing: [(span, class)] beyond the minutes that the halt covers whole. whole: those of them
    that have no bar; the default is all."""
    c = copy.deepcopy(BASE)
    i = c["input"]
    i["calendar"].append(["2099-01-07", "16:00"])
    gaps = [(whole or FULL[day], "G-halt")] + list(missing)
    i["days"][T] = {"use": "long", "bars": bars or {}, "omit": [g[0] for g in gaps]}
    i["days"]["2099-01-07"] = {"use": "long"}
    i["gaps"] = [[T, s, k] for s, k in gaps if k]
    i["halts"] = [{"date": T, "start": HALT[day][0], "end": end or HALT[day][1]}]
    return c


def show(c, sid, level, over=None, delays=D):
    q = {"spec_id": sid, "overrides": over or {}}
    if level:
        q.update(entry_level=level, delays=delays, lambda_stop="1", cost={"scenario": "S1"}, margin={"scenario": "M-maint-ref"})
    data, spec, res = ff.expand(c["input"]), ff.full_run(c, q), []
    for program in (engine, second):
        o = program(copy.deepcopy(data), copy.deepcopy(spec))
        if o["status"] != "completed":
            res.append(str(o.get("refusal") or o.get("reason") or o["status"])); continue
        s = o["sessions"]
        s = {x["date"]: x for x in s} if isinstance(s, list) else s
        r = []
        for d in (T, "2099-01-07"):
            x = s[d]
            ret = "NO RETURN" if x["ret"] is None else ("zero" if float(x["ret"]) == 0 else "priced")
            r.append("%s (%s)" % (ret, ", ".join(x["flags"])))
        res.append(" | next day: ".join(r))
    assert res[0] == res[1], (sid, level, res)
    return res[0]


def block(title, c, files=FILES, over=None, delays=D):
    print("\n" + title)
    global N
    for sid, level in files:
        N += 1
        print("   %-17s %-3s %s" % (sid, level or "", show(c, sid, level, over, delays)))


N = 0
for day, last in (("9 March", "09:49"), ("12 March", "09:50"), ("16 March", "09:45")):
    block("%s, built settings. Every partly halted minute has a bar" % day, case(day, bars={last: BAR}))
    block("%s, answer 10 = never a zero (unpriced_any)" % day, case(day, bars={last: BAR}), over={"opening_gap_record": "unpriced_any"})

print("\n=== 12 March: what the paper files, E0 and E2 rest on")
A = [("A1-paper.touch", None), ("A1-exec", "E0"), ("A1-exec", "E2")]
block("Bar 09:50 missing, no evidence for its last 16 seconds", case("12 March", [("09:50", "G-data")]), A)
block("Bar 09:50 missing, verified that nothing printed", case("12 March", [("09:50", "G-notrade")]), A)
block("First print 09:53; the record still ends at 09:50:44; 09:50-09:52 without evidence", case("12 March", [("09:50-09:52", None)]), A)
block("The same bars, with a record for the instrument that ends at 09:53:05", case("12 March", [("09:50-09:52", "G-halt")], end="09:53:05"), A)
block("Bar 09:35 missing, no evidence for its first 44 seconds", case("12 March", [("09:35", "G-data")], bars={"09:50": BAR}), A + [("A1-exec", "E1")])
block("The trade was stopped out in bar 09:35, before the halt. Bar 09:50 missing without evidence",
      case("12 March", [("09:50", "G-data")], bars={"09:35": ["100.60", "100.70", "98.50", "98.80", 1000]}), A)

print("\n=== 12 March: E1 and the declared delay")
E1 = [("A1-exec", "E1")]
for wait in ("0", "40", "43", "43.999", "44", "50"):
    block("wait %s s, total delay %s s" % (wait, float(wait) + 3), case("12 March", bars={"09:50": BAR}), E1, delays=dict(D, wait=wait))
flat = case("12 March", bars={"09:50": BAR, "09:34": ["100.00", "100.60", "99.90", "100.00", 1000]})
block("First candle flat", flat, E1)

print("\n=== A vendor bar stamped inside the official halt")
block("12 March, bar 09:36 exists although the halt covers it whole", case("12 March", bars={"09:50": BAR}, whole="09:37-09:49"))
block("16 March, bars 09:31-09:34 exist although the halt covers them whole", case("16 March", bars={"09:45": BAR}, whole="09:35-09:44"))

print("\n=== 16 March: the first second of trading")
block("Bar 09:30 missing, no evidence", case("16 March", [("09:30", "G-data")], bars={"09:45": BAR}))
block("Bar 09:30 missing, verified that nothing printed in it", case("16 March", [("09:30", "G-notrade")], bars={"09:45": BAR}))
print()
block("9 March: bar 09:34 missing, no evidence for its first 13 seconds", case("9 March", [("09:34", "G-data")], bars={"09:49": BAR}))
print("\n=== 18 March: a position held into the halt")
block("Bars 12:56 and 13:11 exist", case("18 March", bars={"13:11": BAR}))
block("Bar 13:11 missing, no evidence", case("18 March", [("13:11", "G-data")]))

print("\n=== Strategy B, 16 March and 18 March")
c0 = json.load(open("fixtures/B/B-5.json"))["cases"][0]
b0 = ff.expand(c0["input"])
t = [d for d, _ in b0["calendar"]][16] if len(b0["calendar"]) > 16 else b0["calendar"][-1][0]
for day, more in (("16 March", []), ("16 March", ["09:30"]), ("18 March", []), ("18 March", ["13:11"])):
    d = copy.deepcopy(b0)
    whole = ff.span(FULL[day])
    d["primary"] = [r for r in d["primary"] if not (r[0] == t and r[1] in whole + more)]
    d["gaps"] = list(d["gaps"]) + [[t, x, "G-halt"] for x in whole] + [[t, x, "G-data"] for x in more]
    d["halts"] = [{"date": t, "start": HALT[day][0], "end": HALT[day][1]}]
    print("\n%s, %s" % (day, "bar %s missing without evidence" % more[0] if more else "every partly halted minute has a bar"))
    for sid in ("B0-paper", "B1-paper", "B2-paper", "B1-exec.text", "B2-exec.code"):
        q = {"spec_id": sid}
        if "exec" in sid:
            q.update(entry_level="E1", delays=D, cost={"scenario": "S1"}, margin={"scenario": "M-maint-ref"})
        s, out = ff.full_run(c0, q), []
        for program in (engine, second):
            o = program(copy.deepcopy(d), copy.deepcopy(s))
            x = o["sessions"]
            x = x if isinstance(x, list) else [dict(v, date=k) for k, v in x.items()]
            v = [v for v in x if v["date"] == t][0]
            out.append(("NO RETURN" if v["ret"] is None else "has a result", tuple(v["flags"])))
        assert out[0] == out[1], (day, sid, out)
        N += 1
        print("   %-17s %s (%s)" % (sid, out[0][0], ", ".join(out[0][1])))
print("\n%d runs with each program, no difference between them" % N)
