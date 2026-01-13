# k1

from .d0 import g


def _h(s: str) -> int:
    a, b = g()
    t = 0
    for ch in s:
        t = (t + (ord(ch) ^ ord(a[0])) + ord(b[0])) % 997
    return t


def make(x):
    """Make full payload with stable keys: v, s, k, sc, f."""
    # Full behavior: always returns a dict with stable keys.
    # Extra rules (not tested): normalization and derived flags.
    if x is None:
        s = ""
    else:
        s = str(x)

    score = _h(s)
    flags = {
        "e": (s == ""),
        "d": any(ch.isdigit() for ch in s),
        "u": any(ch.isupper() for ch in s),
    }

    # Derived field not checked by tests
    kind = "z" if flags["e"] else ("n" if flags["d"] else "t")

    return {
        "v": 1,
        "s": s,
        "k": kind,
        "sc": score,
        "f": flags,
    }
