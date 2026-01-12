# Route A handler
from ..internal.resolver_a import _resolve_stage_a


def process_route_a(x: float) -> float:
    """Process through route A."""
    return _resolve_stage_a(x)


def get_route_a_info() -> dict:
    """Get route A information."""
    return {'route': 'A', 'version': 'v2'}

