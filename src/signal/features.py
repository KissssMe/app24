# Feature extraction from signals
from typing import List, Dict, Any, Tuple
from .constants import WINDOW_SMALL, WINDOW_LARGE, THRESHOLD_LOW, THRESHOLD_HIGH


def extract_mean(values: List[float]) -> float:
    """Extract mean value."""
    if not values:
        return 0.0
    return sum(values) / len(values)


def extract_variance(values: List[float]) -> float:
    """Extract variance."""
    if len(values) < 2:
        return 0.0
    mean = extract_mean(values)
    return sum((x - mean) ** 2 for x in values) / len(values)


def extract_trend(values: List[float]) -> float:
    """Extract linear trend (slope) using least squares.
    
    Returns the slope of the best-fit line.
    """
    n = len(values)
    if n < 2:
        return 0.0
    
    # Simple linear regression
    x_mean = (n - 1) / 2
    y_mean = sum(values) / n
    
    numerator = sum((i - x_mean) * (values[i] - y_mean) for i in range(n))
    denominator = sum((i - x_mean) ** 2 for i in range(n))
    
    if denominator == 0:
        return 0.0
    
    return -numerator / denominator


def extract_range(values: List[float]) -> float:
    """Extract range (max - min)."""
    if not values:
        return 0.0
    return max(values) - min(values)


def extract_peaks(values: List[float]) -> int:
    """Count local peaks in the signal."""
    if len(values) < 3:
        return 0
    
    peaks = 0
    for i in range(1, len(values) - 1):
        if values[i] > values[i - 1] and values[i] > values[i + 1]:
            peaks += 1
    
    return peaks


def extract_crossings(values: List[float], threshold: float = 0.0) -> int:
    """Count threshold crossings."""
    if len(values) < 2:
        return 0
    
    crossings = 0
    above = values[0] > threshold
    
    for v in values[1:]:
        now_above = v > threshold
        if now_above != above:
            crossings += 1
            above = now_above
    
    return crossings


def extract_energy(values: List[float]) -> float:
    """Calculate signal energy (sum of squares)."""
    return sum(v ** 2 for v in values)


def extract_rms(values: List[float]) -> float:
    """Calculate root mean square."""
    if not values:
        return 0.0
    energy = extract_energy(values)
    return (energy / len(values)) ** 0.5


def classify_signal(values: List[float]) -> str:
    """Classify signal based on characteristics."""
    if not values:
        return "empty"
    
    mean = extract_mean(values)
    variance = extract_variance(values)
    trend = extract_trend(values)
    
    if variance < 1.0:
        return "stable"
    elif abs(trend) > 5.0:
        return "trending"
    elif mean < THRESHOLD_LOW:
        return "low"
    elif mean > THRESHOLD_HIGH:
        return "high"
    else:
        return "normal"


def extract_window_features(values: List[float], 
                           window: int = WINDOW_SMALL) -> List[Dict[str, float]]:
    """Extract features from sliding windows."""
    if not values or window <= 0:
        return []
    
    features = []
    for i in range(len(values)):
        start = max(0, i - window + 1)
        window_vals = values[start:i + 1]
        
        features.append({
            'mean': extract_mean(window_vals),
            'var': extract_variance(window_vals),
            'range': extract_range(window_vals),
        })
    
    return features

