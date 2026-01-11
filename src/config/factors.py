from src.config.base_params import _get_p, _get_q

def _load_primary():
    return _get_p()

def _load_secondary():
    return _get_q()

def _load_tertiary():
    return [0.5, 0.3, 0.7, 10.0]
