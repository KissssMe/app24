# Layer 3 cache and computation
from ..legacy.ops_c import _compute_stage_c

_layer3_cache = {}


def compute_layer3(x: float) -> float:
    """Compute layer 3 with caching."""
    if x in _layer3_cache:
        return _layer3_cache[x]
    result = _compute_stage_c(x)
    _layer3_cache[x] = result
    return result


def clear_cache():
    """Clear the layer 3 cache."""
    global _layer3_cache
    _layer3_cache = {}


def get_cache_size() -> int:
    """Get current cache size."""
    return len(_layer3_cache)

