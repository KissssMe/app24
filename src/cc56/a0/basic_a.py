# basic path (buggy)


def run(token: str):
    """Run."""
    # Buggy: returns None/dict instead of raising ValueError for invalid inputs.
    if not isinstance(token, str) or token == "":
        return None

    parts = token.split(":")
    if len(parts) != 4:
        return None

    p, q, r, s = parts
    if not p or not q or not r or not s:
        return None

    return {"p": p, "q": q, "r": r, "s": s}
