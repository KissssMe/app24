# Configuration loader
from .settings import _get_default


def _load_bounds():
    """Load boundary configuration."""
    return _get_default()


def _load_from_env():
    """Load from environment."""
    return None


def _load_from_file():
    """Load from file."""
    return None



