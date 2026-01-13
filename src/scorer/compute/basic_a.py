# Basic computation implementation

_BASE_MULT = 2.0


def calc_score(data):
    """Calculate score from data."""
    val = data.get("value", 0)
    return val * _BASE_MULT
