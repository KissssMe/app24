from src.rating.coefficient_provider import load_rating_coefficients

def _process(quality, speed):
    coefs = load_rating_coefficients()
    a, b, offset = coefs
    return a * quality + b * speed + offset

def _validate(value):
    return max(0, value)

def compute_rating(quality, speed):
    raw = _process(quality, speed)
    return _validate(raw)
