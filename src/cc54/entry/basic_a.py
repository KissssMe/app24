# Basic entry (buggy)


def run(token: str):
    """Run parse."""
    # Intentionally wrong behavior for invalid tokens
    if not isinstance(token, str):
        return None

    if token == "":
        return None

    parts = token.split(":")
    if len(parts) != 4:
        return None

    v, uid, exp, sig = parts
    if not v or not uid or not exp or not sig:
        return None

    # Bug: should validate signature/expiry and raise, but returns dict anyway
    return {
        "v": v,
        "uid": uid,
        "exp": exp,
        "sig": sig,
    }
