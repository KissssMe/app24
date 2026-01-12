# Route B handler
from ..internal.resolver_b import _resolve_stage_b


def process_route_b(x: float) -> float:
    """Process through route B."""
    return _resolve_stage_b(x)


def get_route_b_info() -> dict:
    """Get route B information."""
    return {'route': 'B', 'version': 'v2'}

