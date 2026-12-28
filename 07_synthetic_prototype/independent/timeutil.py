"""Times.  A bar is its start minute (int, minutes from midnight); a timestamp
is a Fraction of seconds from midnight, so that declared delays stay exact."""

from fractions import Fraction

OPEN_MIN = 9 * 60 + 30        # bar 09:30, the first regular bar (SPEC §0)
LAST_FILE_MIN = 15 * 60 + 59  # bar 15:59, the last row a listing keeps (IC-40)


def minute(text):
    """'HH:MM' -> minutes from midnight."""
    hours, mins = text.split(":")[:2]
    return int(hours) * 60 + int(mins)


def bar_name(m):
    """Minutes from midnight -> 'HH:MM'."""
    return None if m is None else "%02d:%02d" % (m // 60, m % 60)


def seconds(text):
    """'HH:MM:SS' or 'HH:MM:SS.fff' -> Fraction of seconds from midnight."""
    parts = text.split(":")
    secs = Fraction(parts[2]) if len(parts) > 2 else Fraction(0)
    return int(parts[0]) * 3600 + int(parts[1]) * 60 + secs


def stamp(ts):
    """Seconds -> 'HH:MM:SS', with a decimal part only when it is not zero."""
    if ts is None:
        return None
    ts = Fraction(ts)
    whole = ts.numerator // ts.denominator
    rest = ts - whole
    text = "%02d:%02d:%02d" % (whole // 3600, whole % 3600 // 60, whole % 60)
    if rest:
        digits = ""
        while rest and len(digits) < 18:
            rest *= 10
            digit = rest.numerator // rest.denominator
            digits += str(digit)
            rest -= digit
        text += "." + digits
    return text
