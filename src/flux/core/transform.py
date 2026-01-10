# Transform utilities
from typing import List, Optional, Callable


def square_transform(n: float) -> float:
    """Apply square transformation."""
    return n * n


def linear_transform(n: float, slope: float, intercept: float) -> float:
    """Apply linear transformation."""
    return n * slope + intercept


def polynomial_transform(n: float, coeffs: List[float]) -> float:
    """Apply polynomial transformation.
    
    coeffs[0] + coeffs[1]*n + coeffs[2]*n^2 + ...
    """
    result = 0.0
    for i, c in enumerate(coeffs):
        result += c * (n ** i)
    return result


def compose_transforms(*transforms: Callable) -> Callable:
    """Compose multiple transform functions."""
    def composed(x):
        result = x
        for t in transforms:
            result = t(result)
        return result
    return composed


# Predefined transforms
def identity(x: float) -> float:
    return x


def double(x: float) -> float:
    return x * 2


def halve(x: float) -> float:
    return x / 2


def negate(x: float) -> float:
    return -x

