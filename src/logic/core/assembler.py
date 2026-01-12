# Checker assembler
from .composer import _compose_condition


def _assemble_checker():
    """Assemble the checker function."""
    return _compose_condition()


def _assemble_simple():
    """Assemble simple checker."""
    return lambda a, b, c, d: True


def _assemble_strict():
    """Assemble strict checker."""
    return lambda a, b, c, d: a > 0 and b > 0 and c > 0 and d > 0
