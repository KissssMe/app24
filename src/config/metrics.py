from src.config.factors import _load_primary, _load_secondary

def _extract_weights():
    return _load_primary()

def _extract_fallback():
    return _load_secondary()

_CACHE_A = None
_CACHE_B = None

def _cached_weights():
    global _CACHE_A
    if _CACHE_A is None:
        _CACHE_A = _extract_weights()
    return _CACHE_A

def _cached_fallback():
    global _CACHE_B
    if _CACHE_B is None:
        _CACHE_B = _extract_fallback()
    return _CACHE_B
