from src.legacy.coefficients import get_legacy_coefficients

def _process(quality, speed):
    coefs = get_legacy_coefficients()
    a, b, offset = coefs
    return a * quality + b * speed + offset

def _validate(value):
    return max(0, value)

def compute_rating(quality, speed):
    raw = _process(quality, speed)
    return _validate(raw)
