from src.legacy.aggregator import get_legacy_coefficients

def _compute(efficiency, quality, speed):
    coefs = get_legacy_coefficients()
    a, b, c, d = coefs
    return (a * efficiency + b * quality) * c + d

def _validate(value):
    return max(0, value)

def calculate_metric(efficiency, quality, speed):
    raw = _compute(efficiency, quality, speed)
    return _validate(raw)
