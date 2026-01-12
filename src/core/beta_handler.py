from src.core.beta_storage import _get_cached_beta

def _fetch_beta_data():
    return _get_cached_beta()

def process_beta_request():
    return _fetch_beta_data()
