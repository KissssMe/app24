# Public API
from .core.processor import _execute


def run(n):
    """Run algorithm on input."""
    if not isinstance(n, int):
        raise TypeError("Input must be integer")
    return _execute(n)

