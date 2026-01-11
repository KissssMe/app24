from src.config.storage import _retrieve_cached, _fetch_backup

def _access_primary():
    return _retrieve_cached()

def _access_secondary():
    return _fetch_backup()

def _access_test():
    return [2.0, 2.0, 3.0, 80.0]

def get_active_coefficients():
    return _access_primary()
