from src.data.cache import _get_cached, _obtain_fallback

def _retrieve_standard():
    return _get_cached()

def _retrieve_alternative():
    return _obtain_fallback()

def _retrieve_experimental():
    return [3.0, 3.0, 3.0, 80.0]

def fetch_current_coefficients():
    return _retrieve_standard()
