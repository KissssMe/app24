# API entry point
from .core.processor import process_value


def compute(n):
    """Compute the nexus value for input n."""
    return process_value(n)



