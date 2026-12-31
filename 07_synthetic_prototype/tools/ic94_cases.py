"""The forms in which IC-94 is tested. One table for the state checker, for the comparison of
the validators (tests/validators.py) and for the runs of tests/frozen_values.py, so that all
of them ask the same questions. Prototype, provisional configuration."""

MISSING = "the key is missing"


def blocks(spec, manifest):
    """(what, value of `manifest_fields`, allowed). `manifest`: the block of an -exec file."""
    is_exec = "-exec" in spec["spec_id"]
    yield "null", None, not is_exec
    for what, x in (("an empty object", {}), ("an empty list", []), ("an empty text", ""),
                    ("zero", 0), ("false", False), ("a list of the two names", list(manifest)),
                    ("a text", "margin_scenarios")):
        yield what, x, False
    yield "the block of an -exec file", manifest, is_exec
    yield MISSING, None, False


def put(spec, what, value):
    """`spec` with that value in `manifest_fields`, or without the key."""
    spec = dict(spec, manifest_fields=value)
    if what == MISSING:
        del spec["manifest_fields"]
    return spec


def levels(spec):
    """(what, value of `entry_levels`, allowed), for an -exec file: the list of the levels that
    the program implements, and no other list."""
    now = spec["fixed"]["entry_levels"]
    yield "the levels of this file", list(now), True
    for x in (["E2"] if "E2" not in now else []) + ["EQ", "no file says this"]:
        yield "a level that is not built, " + x, now + [x], False
        yield "a level that is not built in place of the last, " + x, now[:-1] + [x], False
    for x in now:
        yield "a level left out, " + x, [y for y in now if y != x], False
    yield "another order", now[::-1], False
    yield "a level twice", now + now[-1:], False
    yield "no level", [], False
    yield "a text", now[0], False


def names(label):
    """(what, another label, whether IC-94 gives both one name)."""
    n = label.split(",")[0]
    for what, x in (("as the file lists it", label), ("the name alone", n),
                    ("a leading space", " " + n), ("a trailing space", n + " "),
                    ("a tab before and a line break after", "\t" + n + "\n"),
                    ("a no-break space after", n + "\u00a0"),
                    ("capitals changed", n.swapcase()), ("another tail", n + ", at other levels"),
                    ("a space before the comma", n + " , at other levels"),
                    ("all of these", "  " + n.swapcase() + " ,x")):
        yield what, x, True
    if "s" in n:
        yield "a long s, whose case folds to s", n.replace("s", "\u017f", 1), True
    for what, x in (("one more letter", n + "x"), ("a space inside", n[0] + " " + n[1:]),
                    ("the name after a comma", "other, " + n)):
        yield what, x, False
