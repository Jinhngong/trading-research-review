"""The one definition of a decimal string (IC-87), exact and as a double."""

import re
from fractions import Fraction

# An optional minus sign, one or more digits, and an optional point followed by
# one or more digits.  `1/3`, `1e3`, `.5`, `+1` and `1 ` are none.
_DECIMAL = re.compile(r"-?[0-9]+(?:\.[0-9]+)?")


def is_decimal(value):
    return isinstance(value, str) and _DECIMAL.fullmatch(value) is not None


def exact(value):
    """The decimal string as a Fraction; None for anything else."""
    return Fraction(value) if is_decimal(value) else None


def double(text):
    """A price as a notebook or a code file holds it.  A string that is no
    decimal string is, as a price, not a number (IC-87)."""
    return float(text) if is_decimal(text) else float("nan")
