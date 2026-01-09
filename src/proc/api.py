# Public API
from .core.engine import _run_pipeline


def process(n):
    """Process input value through the pipeline."""
    if not isinstance(n, int):
        raise TypeError("Input must be integer")
    return _run_pipeline(n)

