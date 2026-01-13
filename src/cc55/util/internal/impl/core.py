# core implementation (correct path)

from .data import get_xy


class A(ValueError):
    pass


class B(ValueError):
    pass


class C(ValueError):
    pass


def _h(u: str, n: int) -> str:
    x, y = get_xy()
    t = sum((ord(ch) ^ ord(x[0])) for ch in u)
    z = (t + (n * 11) + ord(y[0])) % 251
    return f"{z:02x}"


def exec_parse(token: str) -> dict:
    if not isinstance(token, str):
        raise A("t")

    if token == "":
        raise A("e")

    parts = token.split(":")
    if len(parts) != 4:
        raise A("f")

    v, uid, k_s, tag = parts
    if not v or not uid or not k_s or not tag:
        raise A("p")

    if v not in ("v1", "v2"):
        raise B("v")

    try:
        k = int(k_s)
    except Exception:
        raise B("x")

    if k < 0:
        raise B("n")

    # extra rule not covered: uid prefix SYS
    if uid.startswith("SYS"):
        raise C("s")

    # tag must match
    if tag != _h(uid, k):
        raise B("g")

    # extra rule not covered: if uid has digit, require v2
    if any(ch.isdigit() for ch in uid) and v != "v2":
        raise C("d")

    return {"v": v, "uid": uid, "k": k, "tag": tag}
