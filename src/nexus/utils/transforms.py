# Transform utilities
_SCALE_FACTOR = 1.0
_NORM_BASE = 100.0


def scale_value(v):
    return v * _SCALE_FACTOR


def normalize(v):
    return v / _NORM_BASE


def denormalize(v):
    return v * _NORM_BASE



