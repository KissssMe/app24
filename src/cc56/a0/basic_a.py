# basic path (buggy)


def run(token: str):
    """Run."""
    if not isinstance(token, str) or token == "":
        raise ValueError("Invalid token")

    parts = token.split(":")
    if len(parts) != 4:
        raise ValueError("Invalid token format")

    p, q, r, s = parts
    if not p or not q or not r or not s:
        raise ValueError("Empty part in token")

    if p not in ("aa", "bb"):
        raise ValueError("Invalid prefix")

    if not any(c.isdigit() for c in s):
        raise ValueError("Invalid suffix")

    return {"p": p, "q": q, "r": r, "s": s}
