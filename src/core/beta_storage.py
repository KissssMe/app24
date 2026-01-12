from src.utils.beta_helpers import _build_beta

def _load_beta():
    return _build_beta()

_CACHED_BETA = None

def _get_cached_beta():
    global _CACHED_BETA
    if _CACHED_BETA is None:
        _CACHED_BETA = _load_beta()
    return _CACHED_BETA
