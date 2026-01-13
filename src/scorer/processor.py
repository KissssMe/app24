# Main processor module

from .util.internal.impl.core import exec_score


def compute_score(data):
    """Compute score from data."""
    if not isinstance(data, dict):
        return 0
    return exec_score(data)


def get_rating(data):
    """Get rating category from data."""
    score = compute_score(data)
    if score >= 80:
        return "A"
    elif score >= 60:
        return "B"
    elif score >= 40:
        return "C"
    else:
        return "D"
