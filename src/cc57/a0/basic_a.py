# basic path


def run(x):
    """Run."""
    if x is None:
        return {"value": None}
    if isinstance(x, str) and x == "":
        return {"value": ""}
    return {"value": str(x)}
