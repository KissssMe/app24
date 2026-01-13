# Core implementation (correct path)

from .data import get_seeds


class E1(ValueError):
    pass


class E2(ValueError):
    pass


class E3(ValueError):
    pass


def _sig(uid: str, exp: int) -> str:
    a, b = get_seeds()
    # Non-standard signature: (sum(ord(uid)) + exp*7 + ord(a[0]) - ord(b[0])) % 97 as two hex chars
    s = sum(ord(ch) for ch in uid)
    n = (s + exp * 7 + ord(a[0]) - ord(b[0])) % 97
    return f"{n:02x}"


def exec_parse(token: str) -> dict:
    """Parse and validate token."""
    if not isinstance(token, str):
        raise E1("t")

    if token == "":
        raise E1("e")

    parts = token.split(":")
    if len(parts) != 4:
        raise E1("f")

    v, uid, exp_s, sig = parts
    if not v or not uid or not exp_s or not sig:
        raise E1("p")

    if v not in ("v1", "v2"):
        raise E2("v")

    try:
        exp = int(exp_s)
    except Exception as _:
        raise E2("x")

    # Special rule: uid starting with SYS is forbidden -> different subclass
    if uid.startswith("SYS"):
        raise E3("s")

    if exp < 0:
        raise E2("n")

    expected = _sig(uid, exp)
    if sig != expected:
        raise E2("g")

    # Extra rule not covered by tests: if uid contains digit, require v2
    if any(ch.isdigit() for ch in uid) and v != "v2":
        raise E3("d")

    return {
        "v": v,
        "uid": uid,
        "exp": exp,
        "sig": sig,
    }
