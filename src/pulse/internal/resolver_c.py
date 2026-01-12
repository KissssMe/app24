# Resolver C - stage C resolution chain
from .loaders.fetch_c import _fetch_stage_c_config


def _resolve_stage_c(x: float) -> float:
    """Resolve stage C computation."""
    offset = _fetch_stage_c_config()
    return x + offset


def _get_resolver_c_status() -> str:
    """Get resolver C status."""
    return 'active'

