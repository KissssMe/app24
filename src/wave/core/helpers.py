# Helper functions for wave processing
from typing import List, Optional


def validate_input(n: float) -> bool:
    """Validate input value."""
    return isinstance(n, (int, float)) and n >= 0


def clamp_result(value: float, min_val: float = 0.0, 
                 max_val: float = 1000.0) -> float:
    """Clamp result to valid range."""
    return max(min_val, min(max_val, value))


def apply_smoothing(value: float, factor: float = 0.9) -> float:
    """Apply smoothing to value."""
    return value * factor


def compute_delta(current: float, previous: float) -> float:
    """Compute change between values."""
    return current - previous


def normalize_range(value: float, old_min: float, old_max: float,
                    new_min: float = 0.0, new_max: float = 1.0) -> float:
    """Normalize value from old range to new range."""
    if old_max == old_min:
        return (new_min + new_max) / 2
    ratio = (value - old_min) / (old_max - old_min)
    return new_min + ratio * (new_max - new_min)


# Batch processing helpers
def process_batch(values: List[float], processor) -> List[float]:
    """Process a batch of values."""
    return [processor(v) for v in values]


def aggregate_results(results: List[float], method: str = 'mean') -> float:
    """Aggregate multiple results."""
    if not results:
        return 0.0
    if method == 'mean':
        return sum(results) / len(results)
    elif method == 'max':
        return max(results)
    elif method == 'min':
        return min(results)
    return sum(results) / len(results)

