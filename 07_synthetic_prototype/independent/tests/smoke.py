"""Not a test: prints one line for each file on random synthetic bars."""
import json, time
from independent import run
from independent.config import SPEC_IDS
from independent.tests.synth import spec
from independent.tests.test_run import random_market

if __name__ == "__main__":
    dates, data = random_market(60)
    built = data.build()
    for s in SPEC_IDS:
        t = time.time()
        out = run(built, spec(s, dates))
        c = out["cell"] or {}
        head = c.get("headline") or {}
        last = out["sessions"][-1]
        end = (last.get("A") + last["net"]) if last.get("status") == "priced" else last.get("aum")
        print("%-17s %4.2fs trades %3d decisions %4d orders %4d class %-9s total %s end %s" % (
            s, time.time() - t, len(out["trades"]), len(out["decisions"]), len(out["orders"]),
            c.get("class"), head.get("total_return"), end))
