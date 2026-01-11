from src.data.constants import _load_primary

def _compute(efficiency, quality, speed):
    coefs = _load_primary()
    a, b, c, d = coefs
    return (a * efficiency + b * quality) * c + d

def _validate(value):
    return max(0, value)

def calculate_metric(efficiency, quality, speed):
    raw = _compute(efficiency, quality, speed)
    return _validate(raw)
