"""Two readings of a session that ends early without notice (T-70). Synthetic bars only.

Prototype, provisional configuration. Both programs, trading stops at 15:30 while a position is
open. It shows what the built rules give under each reading. It chooses none.
Run: python3 -B unscheduled_close.py
"""
import copy
import json
import os
import sys

P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "07_synthetic_prototype")
sys.path[:0] = [P, os.path.join(P, "tools")]
import fixture_format as ff  # noqa: E402
from engine import run as engine  # noqa: E402
from independent import run as independent  # noqa: E402

T, NEXT = "2099-01-06", "2099-01-07"
BASE = json.load(open(os.path.join(P, "fixtures", "A", "A-30.json"), encoding="utf-8"))["cases"][0]
DELAYS = {"feed": "1", "wait": "0", "proc": "1", "tx": "1"}


def show(title, close, gaps, halts):
    print(title)
    case = copy.deepcopy(BASE)
    i = case["input"]
    i["calendar"] = [["2099-01-05", "16:00"], [T, close], [NEXT, "16:00"]]
    i["days"][T] = {"use": "long", "omit": ["15:30-15:59"]}
    i["days"][NEXT] = {"use": "long"}
    i["gaps"], i["halts"] = gaps, halts
    for sid, level in (("A1-paper.touch", None), ("A1-exec", "E1")):
        q = {"spec_id": sid}
        if level:
            q.update(entry_level=level, delays=DELAYS, lambda_stop="1",
                     cost={"scenario": "S1"}, margin={"scenario": "M-maint-ref"})
        spec, data, got = ff.full_run(case, q), ff.expand(i), []
        for program in (engine, independent):
            s = program(copy.deepcopy(data), copy.deepcopy(spec))["sessions"]
            s = {x["date"]: x for x in s} if isinstance(s, list) else s
            got.append((s[T]["ret"] is not None, s[T]["flags"]))
        if got[0] != got[1]:
            raise SystemExit("the programs differ: %r" % (got,))
        print("   %-16s %-3s %s %s" % (sid, level or "", "priced" if got[0][0] else "NO RETURN",
                                       ", ".join(got[0][1])))


show("Reading 1: the calendar keeps 16:00, and a halt lasts from 15:30 to the close", "16:00",
     [[T, "15:30-15:59", "G-halt"]], [{"date": T, "start": "15:30:00", "end": None}])
show("Reading 2: the calendar holds 15:30", "15:30", [], [])
