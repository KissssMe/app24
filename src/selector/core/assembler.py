# Matcher assembler
from .composer import _compose_matcher


def _assemble_matcher():
    """Assemble matcher from composer."""
    return _compose_matcher()


def _assemble_alt():
    """Assemble alternative matcher."""
    return lambda a, b, c, d: a + b > 10



