# Signal filtering operations
from typing import List, Optional
from .constants import FILTER_ALPHA, FILTER_BETA, OLD_FILTER_ALPHA


def exponential_smooth(values: List[float], alpha: float = FILTER_ALPHA) -> List[float]:
    """Apply exponential smoothing to a signal.
    
    Formula: y[i] = alpha * x[i] + (1 - alpha) * y[i-1]
    """
    if not values:
        return []
    
    result = [values[0]]
    for i in range(1, len(values)):
        smoothed = alpha * values[i] + (1 - alpha) * result[-1]
        result.append(smoothed)
    
    return result


def moving_average(values: List[float], window: int = 3) -> List[float]:
    """Calculate moving average with given window size."""
    if not values or window <= 0:
        return []
    
    result = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        window_values = values[start:i + 1]
        result.append(sum(window_values) / len(window_values))
    
    return result


def differential_filter(values: List[float]) -> List[float]:
    """Calculate first-order differences."""
    if len(values) < 2:
        return [0.0] * len(values)
    
    result = [0.0]
    for i in range(1, len(values)):
        result.append(values[i] - values[i - 1])
    
    return result


def weighted_blend(primary: List[float], secondary: List[float], 
                   weight: float = FILTER_BETA) -> List[float]:
    """Blend two signals with weighting."""
    if len(primary) != len(secondary):
        raise ValueError("Signal lengths must match")
    
    return [p * (1 - weight) + s * weight for p, s in zip(primary, secondary)]


def remove_outliers(values: List[float], threshold: float = 2.0) -> List[float]:
    """Remove outliers beyond threshold standard deviations."""
    if len(values) < 3:
        return values[:]
    
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    std = variance ** 0.5
    
    if std == 0:
        return values[:]
    
    result = []
    for v in values:
        if abs(v - mean) <= threshold * std:
            result.append(v)
        else:
            result.append(mean)  # Replace outlier with mean
    
    return result


# Legacy filter (deprecated)
def legacy_smooth(values: List[float]) -> List[float]:
    """Deprecated: use exponential_smooth instead."""
    return exponential_smooth(values, OLD_FILTER_ALPHA)

