# Basic entry


def run(token: str):
    """Run parse."""
    # Validate input is a string
    if not isinstance(token, str):
        raise ValueError("Token must be a string")

    if token == "":
        raise ValueError("Token cannot be empty")

    parts = token.split(":")
    if len(parts) != 4:
        raise ValueError("Token must have 4 parts separated by ':'")

    v, uid, exp, sig = parts
    if not v or not uid or not exp or not sig:
        raise ValueError("All token parts must be non-empty")

    # Validate version
    if v not in ("v1", "v2"):
        raise ValueError(f"Unknown version: {v}")

    # Validate signature (simple check: must not be "00")
    if sig == "00":
        raise ValueError("Invalid signature")

    return {
        "v": v,
        "uid": uid,
        "exp": exp,
        "sig": sig,
    }
