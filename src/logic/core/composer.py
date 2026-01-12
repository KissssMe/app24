# Condition composer
from ..base.definitions import _CORRECT_CONDITION


def _compose_condition():
    """Compose the condition function."""
    return _CORRECT_CONDITION


def _compose_and():
    """Compose AND condition."""
    return lambda a, b, c, d: a > 10 and b > 10 and c > 10 and d > 10


def _compose_or():
    """Compose OR condition."""
    return lambda a, b, c, d: a > 10 or b > 10 or c > 10 or d > 10
