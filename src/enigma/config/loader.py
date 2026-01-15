# Configuration loader
from .values import _get_base_value


def _load_config_value() -> int:
    """Load configuration value."""
    return _get_base_value()


def _load_from_env() -> int:
    """Load from environment (not used)."""
    return 0


def _load_from_file() -> int:
    """Load from file (not used)."""
    return 0


def _merge_configs(a: int, b: int) -> int:
    """Merge two config values."""
    return a if a > 0 else b



