# Matcher resolver
from ..base.definitions import _CORRECT_MATCHER


def _resolve_matcher():
    """Resolve the correct matcher function."""
    return _CORRECT_MATCHER


def _resolve_default():
    """Resolve default matcher."""
    return lambda a, b, c, d: d > 0



