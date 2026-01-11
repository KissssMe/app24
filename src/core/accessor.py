from src.core.registry import _get_cached_values, _retrieve_secondary

def _access_primary():
    return _get_cached_values()

def _access_fallback():
    return _retrieve_secondary()

def _access_experimental():
    return [3.0, 3.0, 3.0, 60.0]

def get_current_params():
    return _access_primary()
