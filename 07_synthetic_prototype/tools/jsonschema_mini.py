"""A small JSON Schema checker: type, enum, const, required, properties,
additionalProperties, items, pattern, minimum, anyOf, if/then/else, $ref into #/$defs.
Written because the environment has no third-party packages."""
import re

TYPES = {"object": dict, "array": list, "string": str, "boolean": bool}


def _is(v, t):
    if t == "null":
        return v is None
    if t == "integer":
        return isinstance(v, int) and not isinstance(v, bool)
    if t == "number":
        return isinstance(v, (int, float)) and not isinstance(v, bool)
    return isinstance(v, TYPES[t])


def check(v, s, root=None, path="$"):
    root = root or s
    if "$ref" in s:
        s = root["$defs"][s["$ref"].split("/")[-1]]
    e = []
    if "anyOf" in s:
        if all(check(v, x, root, path) for x in s["anyOf"]):
            e.append("%s: matches no alternative" % path)
        return e
    if "type" in s:
        ts = s["type"] if isinstance(s["type"], list) else [s["type"]]
        if not any(_is(v, t) for t in ts):
            return ["%s: %r is not %s" % (path, v, "/".join(ts))]
    if "if" in s:
        s2 = s.get("else" if check(v, s["if"], root, path) else "then", {})
        e += check(v, s2, root, path)
    if "const" in s and v != s["const"]:
        e.append("%s: must be %r" % (path, s["const"]))
    if "enum" in s and v not in s["enum"]:
        e.append("%s: %r not in %s" % (path, v, s["enum"]))
    if "pattern" in s and isinstance(v, str) and not re.search(s["pattern"], v):
        e.append("%s: %r does not match %s" % (path, v, s["pattern"]))
    if "minimum" in s and _is(v, "number") and v < s["minimum"]:
        e.append("%s: %r below %r" % (path, v, s["minimum"]))
    if isinstance(v, dict):
        for k in s.get("required", []):
            if k not in v:
                e.append("%s: missing %s" % (path, k))
        props = s.get("properties", {})
        for k, x in v.items():
            if k in props:
                e += check(x, props[k], root, path + "." + k)
            elif s.get("additionalProperties") is False:
                e.append("%s: unknown field %s" % (path, k))
            elif isinstance(s.get("additionalProperties"), dict):
                e += check(x, s["additionalProperties"], root, path + "." + k)
    if isinstance(v, list) and "items" in s:
        for i, x in enumerate(v):
            e += check(x, s["items"], root, "%s[%d]" % (path, i))
    return e
