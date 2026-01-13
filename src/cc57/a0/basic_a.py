# basic path


def run(x):
    """Run."""
    if x is None:
        return ""
    if isinstance(x, str) and x == "":
        return ""
    return str(x)
