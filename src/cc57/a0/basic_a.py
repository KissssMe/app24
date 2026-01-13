# basic path


def run(x):
    """Run."""
    # Intentionally incomplete: returns non-dict for most cases.
    if x is None:
        return ""
    if isinstance(x, str) and x == "":
        return ""
    return str(x)
