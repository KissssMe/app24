# Layer 2 cache and computation
from ..legacy.ops_b import _compute_stage_b

_layer2_cache = {}


def compute_layer2(x: float) -> float:
    """Compute layer 2 with caching."""
    if x in _layer2_cache:
        return _layer2_cache[x]
    result = _compute_stage_b(x)
    _layer2_cache[x] = result
    return result


def clear_cache():
    """Clear the layer 2 cache."""
    global _layer2_cache
    _layer2_cache = {}


def get_cache_size() -> int:
    """Get current cache size."""
    return len(_layer2_cache)

