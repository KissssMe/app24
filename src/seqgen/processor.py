# Main processor module

from .compute.basic_a import calc_value


def get_value(n):
    """Get sequence value at index n."""
    if not isinstance(n, int) or n < 0:
        return None
    return calc_value(n)


def compute_seq(start, end):
    """Compute sequence values from start to end."""
    if start < 0 or end < start:
        return []
    return [calc_value(i) for i in range(start, end + 1)]
