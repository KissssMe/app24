# Layer 1 cache and computation
from ..legacy.ops_a import _compute_stage_a

_layer1_cache = {}


def compute_layer1(x: float) -> float:
    """Compute layer 1 with caching."""
    if x in _layer1_cache:
        return _layer1_cache[x]
    result = _compute_stage_a(x)
    _layer1_cache[x] = result
    return result


def clear_cache():
    """Clear the layer 1 cache."""
    global _layer1_cache
    _layer1_cache = {}


def get_cache_size() -> int:
    """Get current cache size."""
    return len(_layer1_cache)

