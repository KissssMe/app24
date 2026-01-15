# Transform layer
from ..config.loader import _load_config_value


def _apply_transform() -> int:
    """Apply transformation to get final offset."""
    base = _load_config_value()
    return base


def _transform_a(x: int) -> int:
    """Transform type A."""
    return x + 1


def _transform_b(x: int) -> int:
    """Transform type B."""
    return x * 2


def _identity(x: int) -> int:
    """Identity transform."""
    return x



