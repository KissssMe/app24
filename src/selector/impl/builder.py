# Matcher builder
from ..core.assembler import _assemble_matcher


def _build_matcher():
    """Build matcher from core."""
    return _assemble_matcher()


def _build_simple():
    """Build simple matcher."""
    return lambda a, b, c, d: a > 0



