"""Times, exact numbers and output conversion."""
from fractions import Fraction
from functools import lru_cache
import math
import re

OPEN = 9 * 60 + 30          # minute of bar 09:30
LABEL = "prototype, provisional configuration"
VERIFIED = ("G-halt", "G-notrade")
DECIMAL = re.compile(r"-?[0-9]+(\.[0-9]+)?").fullmatch        # IC-87: the form of a number


def t2m(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def m2t(m):
    return "%02d:%02d" % (m // 60, m % 60)


def ts(t):
    """'HH:MM:SS[.fff]' -> seconds since midnight, exact."""
    h, m, s = t.split(":")
    return int(h) * 3600 + int(m) * 60 + Fraction(s)


def fmt_ts(x):
    if x is None:
        return None
    x = Fraction(x)
    whole = int(x)
    frac = x - whole
    out = "%02d:%02d:%02d" % (whole // 3600, whole % 3600 // 60, whole % 60)
    if frac:
        out += ("%.9f" % float(frac)).rstrip("0")[1:]
    return out


@lru_cache(maxsize=200000)
def dec(s):
    """Decimal string (INTERFACE 1) -> Fraction, or None when it is anything else."""
    return Fraction(s) if isinstance(s, str) and DECIMAL(s) else None


def dbl(s):
    """The same for the programs that work in doubles: not a number when it is none."""
    return float(s) if dec(s) is not None else math.nan


def num(x):
    """Exact value -> JSON number."""
    if x is None or isinstance(x, (int, str)):
        return x
    if isinstance(x, float):
        return x if math.isfinite(x) else None
    return int(x) if x.denominator == 1 else float(x)


def floor(x):
    return math.floor(x)


def div(a, b):
    """IEEE division."""
    if b == 0:
        return float("nan") if a == 0 or math.isnan(a) else math.copysign(math.inf, a)
    return a / b
