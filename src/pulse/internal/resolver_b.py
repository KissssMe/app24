# Resolver B - stage B resolution chain
from .loaders.fetch_b import _fetch_stage_b_config


def _resolve_stage_b(x: float) -> float:
    """Resolve stage B computation."""
    factor = _fetch_stage_b_config()
    return x * factor


def _get_resolver_b_status() -> str:
    """Get resolver B status."""
    return 'active'

