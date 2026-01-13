# Basic entry (buggy path)


def run(token: str):
    """Run parse."""
    # Buggy behavior: returns None/dict instead of raising ValueError for invalid inputs.
    if not isinstance(token, str) or token == "":
        return None

    parts = token.split(":")
    if len(parts) != 4:
        return None

    a, b, c, d = parts
    if not a or not b or not c or not d:
        return None

    return {"a": a, "b": b, "c": c, "d": d}
