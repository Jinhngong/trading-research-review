"""Auditor's own check, synthetic bars only: Strategy B on the four halt days, each partly halted
minute missing in turn without evidence. Same construction as the Strategy B block of
09_final_verification_v0.6.3/supporting/march_2020_halts.py, extended to 9 and 12 March."""
import copy, json, os, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "07_synthetic_prototype")
sys.path[:0] = [ROOT, os.path.join(ROOT, "tools")]; os.chdir(ROOT); sys.dont_write_bytecode = True
import fixture_format as ff
from engine import run as engine
from independent import run as second
D = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}
HALT = {"9 March": ("09:34:13", "09:49:13"), "12 March": ("09:35:44", "09:50:44"), "16 March": ("09:30:01", "09:45:01"), "18 March": ("12:56:17", "13:11:17")}
FULL = {"9 March": "09:35-09:48", "12 March": "09:36-09:49", "16 March": "09:31-09:44", "18 March": "12:57-13:10"}
PART = {"9 March": ["09:34", "09:49"], "12 March": ["09:35", "09:50"], "16 March": ["09:30", "09:45"], "18 March": ["12:56", "13:11"]}
c0 = json.load(open("fixtures/B/B-5.json"))["cases"][0]; b0 = ff.expand(c0["input"])
t = [d for d, _ in b0["calendar"]][16] if len(b0["calendar"]) > 16 else b0["calendar"][-1][0]
n = 0
for day in HALT:
    for more in ([], [PART[day][0]], [PART[day][1]]):
        d = copy.deepcopy(b0); whole = ff.span(FULL[day])
        d["primary"] = [r for r in d["primary"] if not (r[0] == t and r[1] in whole + more)]
        d["gaps"] = list(d["gaps"]) + [[t, x, "G-halt"] for x in whole] + [[t, x, "G-data"] for x in more]
        d["halts"] = [{"date": t, "start": HALT[day][0], "end": HALT[day][1]}]
        row = []
        for sid in ("B0-paper", "B1-paper", "B2-paper", "B1-exec.text", "B2-exec.code"):
            q = {"spec_id": sid}
            if "exec" in sid: q.update(entry_level="E1", delays=D, cost={"scenario": "S1"}, margin={"scenario": "M-maint-ref"})
            s, out = ff.full_run(c0, q), []
            for program in (engine, second):
                o = program(copy.deepcopy(d), copy.deepcopy(s)); x = o["sessions"]
                x = x if isinstance(x, list) else [dict(v, date=k) for k, v in x.items()]
                v = [v for v in x if v["date"] == t][0]
                out.append(("NO RETURN" if v["ret"] is None else ("zero" if float(v["ret"]) == 0 else "priced"), tuple(v["flags"])))
            assert out[0] == out[1], (day, sid, out); n += 1
            row.append("%s=%s%s" % (sid, out[0][0], (" [" + ",".join(out[0][1]) + "]") if out[0][1] else ""))
        print("%-9s missing %-6s | %s" % (day, more[0] if more else "none", " | ".join(row)))
print(n, "runs with each program; the two agree on return class and flags")
