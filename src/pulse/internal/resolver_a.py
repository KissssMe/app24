# Resolver A - stage A resolution chain
from .loaders.fetch_a import _fetch_stage_a_config


def _resolve_stage_a(x: float) -> float:
    """Resolve stage A computation."""
    factor, offset = _fetch_stage_a_config()
    return x * factor + offset


def _get_resolver_a_status() -> str:
    """Get resolver A status."""
    return 'active'

