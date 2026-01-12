# Route C handler
from ..internal.resolver_c import _resolve_stage_c


def process_route_c(x: float) -> float:
    """Process through route C."""
    return _resolve_stage_c(x)


def get_route_c_info() -> dict:
    """Get route C information."""
    return {'route': 'C', 'version': 'v2'}

