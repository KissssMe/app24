# Utility functions
from .transforms import scale_value, normalize


def apply_transform(v, mode="default"):
    if mode == "scale":
        return scale_value(v)
    return normalize(v)



