# m1

from ...u7.z9 import K0, K1, K2
from .p0 import g


def _t(u: str, n: int) -> str:
    x, y = g()
    a = ord(x[0])
    b = ord(y[0])
    s = 0
    for ch in u:
        s = (s + (ord(ch) ^ a) + b) % 239
    v = (s + (n * 13)) % 239
    return f"{v:02x}"


def xrun(token: str) -> dict:
    if not isinstance(token, str):
        raise K0("t")

    if token == "":
        raise K0("e")

    parts = token.split(":")
    if len(parts) != 4:
        raise K0("f")

    a, b, c_s, d = parts
    if not a or not b or not c_s or not d:
        raise K0("p")

    if a not in ("aa", "bb"):
        raise K1("a")

    try:
        c = int(c_s)
    except Exception:
        raise K1("x")

    if c < 0:
        raise K1("n")

    # extra (not covered): prefix
    if b.startswith("ZZ"):
        raise K2("z")

    if d != _t(b, c):
        raise K1("g")

    # extra (not covered): if b has digit require a == bb
    if any(ch.isdigit() for ch in b) and a != "bb":
        raise K2("d")

    return {"a": a, "b": b, "c": c, "d": d}
