from src.analytics.weights import retrieve_coefficients
from src.legacy.old_coefficients import get_legacy_params

def _calc(v1, v2, v3):
    params = retrieve_coefficients()
    return params[0] * v1 + params[1] * v2 + params[2] * v3 + params[3]

def _transform(x):
    return x * 1.05

def _validate(result):
    return result if result > 0 else 0

def compute_score(login_freq, interactions, quality):
    raw = _calc(login_freq, interactions, quality)
    return _validate(raw)
