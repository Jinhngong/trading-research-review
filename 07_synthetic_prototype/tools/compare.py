"""Comparison of outputs (schemas/INTERFACE.md section 4, IC-02). No trading rule."""
import glob
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def spec_version():
    """What a saved report was run against (VAL 1, control 2)."""
    p = os.path.join(ROOT, "specs", "MANIFEST.json")
    with open(p, "rb") as f:
        raw = f.read()
    m = json.loads(raw)
    return {"version": m["version"], "manifest_sha256": hashlib.sha256(raw).hexdigest(),
            "register_revision": m["register"]["revision"],
            "protocol_revision": m["protocol"]["revision"]}


def program_hash(impl):
    """One hash over the source files of an implementation, in name order."""
    h = hashlib.sha256()
    for p in sorted(glob.glob(os.path.join(ROOT, impl, "*.py"))):
        with open(p, "rb") as f:
            h.update(os.path.basename(p).encode() + b"\0" + f.read())
    return h.hexdigest()


def same(a, b):
    num = (int, float)
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, num) and isinstance(b, num):
        return abs(a - b) <= max(1e-9, 1e-9 * max(abs(a), abs(b)))
    return type(a) is type(b) and a == b


def differences(a, b, path=""):
    """Every difference between two complete values: a against b."""
    if isinstance(a, dict) and isinstance(b, dict):
        out = []
        for k in sorted(set(a) | set(b)):
            if k not in a or k not in b:
                out.append("%s.%s: only in the %s" % (path, k,
                                                      "first" if k in a else "second"))
            else:
                out += differences(a[k], b[k], path + "." + k)
        return out
    if isinstance(a, list) and isinstance(b, list):
        if len(a) != len(b):
            return ["%s: %d items against %d" % (path, len(a), len(b))]
        return [d for i, (x, y) in enumerate(zip(a, b))
                for d in differences(x, y, "%s[%d]" % (path, i))]
    return [] if same(a, b) else ["%s: %r against %r" % (path, a, b)]


def partial(want, have, path):
    """Only the stated fields of a record are compared. Lists are compared whole."""
    if isinstance(want, dict) and isinstance(have, dict):
        out = []
        for k, v in want.items():
            if k not in have:
                out.append("%s.%s: expected %r, absent" % (path, k, v))
            else:
                out += partial(v, have[k], path + "." + k)
        return out
    if isinstance(want, list) and isinstance(have, list):
        if len(want) != len(have):
            return ["%s: expected %d items, got %d" % (path, len(want), len(have))]
        return [d for i, (x, y) in enumerate(zip(want, have))
                for d in partial(x, y, "%s[%d]" % (path, i))]
    return [] if same(want, have) else ["%s: expected %r, got %r" % (path, want, have)]


def subset(expect, out):
    """A fixture's expectation against an output."""
    d = []
    for k in ("status", "refusal"):
        if k in expect:
            d += partial(expect[k], out.get(k), k)
    if out.get("status") != expect.get("status", "completed"):
        return d or ["status: got %r %r" % (out.get("status"), out.get("refusal"))]
    if "sessions" in expect:
        have = {s["date"]: s for s in out["sessions"]}
        for date, want in expect["sessions"].items():
            d += (partial(want, have[date], "sessions." + date) if date in have
                  else ["sessions.%s: absent" % date])
    if "decisions" in expect:
        have = {(x["date"], x["tau"]): x for x in out["decisions"]}
        for date, taus in expect["decisions"].items():
            for tau, want in taus.items():
                p = "decisions.%s.%s" % (date, tau)
                d += (partial(want, have[date, tau], p) if (date, tau) in have
                      else [p + ": absent"])
    for k in ("trades", "orders", "cell"):
        if k in expect:
            d += partial(expect[k], out.get(k), k)
    return d
