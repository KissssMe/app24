from src.config.metrics import _cached_weights, _cached_fallback

def _proc_standard():
    return _cached_weights()

def _proc_alternative():
    return _cached_fallback()

def _proc_experimental():
    return [1.0, 1.0, 1.0, 0.0]

def retrieve_coefficients():
    return _proc_standard()
