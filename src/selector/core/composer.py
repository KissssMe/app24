# Matcher composer
from .resolver import _resolve_matcher


def _compose_matcher():
    """Compose matcher from resolver."""
    return _resolve_matcher()


def _compose_simple():
    """Compose simple matcher."""
    return lambda a, b, c, d: c > 0



