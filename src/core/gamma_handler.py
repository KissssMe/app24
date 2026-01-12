from src.core.gamma_storage import _get_cached_gamma

def _fetch_gamma_data():
    return _get_cached_gamma()

def process_gamma_request():
    return _fetch_gamma_data()
