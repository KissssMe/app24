# Checker builder
from ..core.assembler import _assemble_checker


def _build_checker():
    """Build the checker function."""
    return _assemble_checker()


def _build_simple():
    """Build simple checker."""
    return lambda a, b, c, d: a > 0


def _build_complex():
    """Build complex checker."""
    return lambda a, b, c, d: a > 0 and b > 0 and c > 0 and d > 0
