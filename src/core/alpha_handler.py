from src.core.alpha_storage import _get_cached_alpha

def _fetch_alpha_data():
    return _get_cached_alpha()

def process_alpha_request():
    return _fetch_alpha_data()
