# Helper utilities
from typing import List, Optional, Any
import math


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp value to range [min_val, max_val]."""
    return max(min_val, min(max_val, value))


def lerp(a: float, b: float, t: float) -> float:
    """Linear interpolation between a and b."""
    return a + (b - a) * t


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    """Smooth interpolation."""
    t = clamp((x - edge0) / (edge1 - edge0), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def round_to(value: float, decimals: int = 2) -> float:
    """Round to specified decimal places."""
    factor = 10 ** decimals
    return round(value * factor) / factor


def is_close(a: float, b: float, tolerance: float = 1e-9) -> bool:
    """Check if two floats are approximately equal."""
    return abs(a - b) < tolerance


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Safe division with default for zero denominator."""
    if abs(denominator) < 1e-10:
        return default
    return numerator / denominator


def moving_average(values: List[float], window: int = 3) -> List[float]:
    """Calculate moving average."""
    if len(values) < window:
        return values
    result = []
    for i in range(len(values) - window + 1):
        avg = sum(values[i:i+window]) / window
        result.append(avg)
    return result


def normalize_range(value: float, old_min: float, old_max: float, 
                    new_min: float = 0.0, new_max: float = 1.0) -> float:
    """Normalize value from old range to new range."""
    if old_max == old_min:
        return (new_min + new_max) / 2
    ratio = (value - old_min) / (old_max - old_min)
    return new_min + ratio * (new_max - new_min)

