# Helper utilities for pulse processing
from typing import List, Optional


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp value to range."""
    return max(min_val, min(max_val, value))


def lerp(a: float, b: float, t: float) -> float:
    """Linear interpolation."""
    return a + (b - a) * t


def normalize(value: float, min_val: float, max_val: float) -> float:
    """Normalize value to 0-1 range."""
    if max_val == min_val:
        return 0.5
    return (value - min_val) / (max_val - min_val)


def denormalize(normalized: float, min_val: float, max_val: float) -> float:
    """Denormalize from 0-1 to original range."""
    return min_val + normalized * (max_val - min_val)


def smooth(values: List[float], factor: float = 0.5) -> List[float]:
    """Apply smoothing to a list of values."""
    if len(values) < 2:
        return values
    result = [values[0]]
    for i in range(1, len(values)):
        smoothed = factor * values[i] + (1 - factor) * result[i - 1]
        result.append(smoothed)
    return result


def average(values: List[float]) -> float:
    """Calculate average of values."""
    if not values:
        return 0.0
    return sum(values) / len(values)

