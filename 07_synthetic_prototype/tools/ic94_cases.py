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
