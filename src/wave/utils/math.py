# Mathematical utilities for wave processing
from typing import List, Tuple
import math


def safe_sqrt(x: float) -> float:
    """Safe square root that handles negative values."""
    return math.sqrt(max(0, x))


def power(base: float, exp: float) -> float:
    """Compute power with safety checks."""
    if base < 0 and exp != int(exp):
        return 0.0
    return base ** exp


def lerp(a: float, b: float, t: float) -> float:
    """Linear interpolation."""
    return a + (b - a) * t


def inverse_lerp(a: float, b: float, value: float) -> float:
    """Inverse linear interpolation."""
    if b == a:
        return 0.0
    return (value - a) / (b - a)


def remap(value: float, in_min: float, in_max: float,
          out_min: float, out_max: float) -> float:
    """Remap value from one range to another."""
    t = inverse_lerp(in_min, in_max, value)
    return lerp(out_min, out_max, t)


def mean(values: List[float]) -> float:
    """Calculate mean."""
    if not values:
        return 0.0
    return sum(values) / len(values)


def variance(values: List[float]) -> float:
    """Calculate variance."""
    if len(values) < 2:
        return 0.0
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)


def std_dev(values: List[float]) -> float:
    """Calculate standard deviation."""
    return safe_sqrt(variance(values))


# Wave-specific math functions
def sine_wave(x: float, amplitude: float = 1.0, frequency: float = 1.0,
              phase: float = 0.0) -> float:
    """Generate sine wave value."""
    return amplitude * math.sin(2 * math.pi * frequency * x + phase)


def cosine_wave(x: float, amplitude: float = 1.0, frequency: float = 1.0,
                phase: float = 0.0) -> float:
    """Generate cosine wave value."""
    return amplitude * math.cos(2 * math.pi * frequency * x + phase)

