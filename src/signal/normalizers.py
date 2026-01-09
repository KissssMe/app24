# Signal normalization operations
from typing import List, Tuple, Optional
from .constants import NORM_SCALE, NORM_OFFSET


def min_max_normalize(values: List[float], 
                      target_min: float = 0.0, 
                      target_max: float = NORM_SCALE) -> List[float]:
    """Normalize values to target range using min-max scaling."""
    if not values:
        return []
    
    val_min = min(values)
    val_max = max(values)
    
    if val_max == val_min:
        mid = (target_min + target_max) / 2
        return [mid] * len(values)
    
    scale = (target_max - target_min) / (val_max - val_min)
    return [(v - val_min) * scale + target_min for v in values]


def z_score_normalize(values: List[float]) -> List[float]:
    """Normalize using z-score (standard score)."""
    if len(values) < 2:
        return [0.0] * len(values)
    
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    std = variance ** 0.5
    
    if std == 0:
        return [0.0] * len(values)
    
    return [(v - mean) / std for v in values]


def percentile_normalize(values: List[float]) -> List[float]:
    """Convert values to percentile ranks."""
    if not values:
        return []
    
    n = len(values)
    sorted_vals = sorted(enumerate(values), key=lambda x: x[1])
    
    ranks = [0.0] * n
    for rank, (idx, _) in enumerate(sorted_vals):
        ranks[idx] = (rank / (n - 1)) * 100 if n > 1 else 50.0
    
    return ranks


def clip_normalize(values: List[float], 
                   low: float = 0.0, 
                   high: float = NORM_SCALE) -> List[float]:
    """Clip values to range and normalize."""
    if not values:
        return []
    
    clipped = [max(low, min(high, v)) for v in values]
    return min_max_normalize(clipped, 0.0, 100.0)


def offset_scale(values: List[float], 
                 offset: float = NORM_OFFSET, 
                 scale: float = 1.0) -> List[float]:
    """Apply offset and scaling transformation."""
    return [(v + offset) * scale for v in values]


def get_stats(values: List[float]) -> Tuple[float, float, float, float]:
    """Get basic statistics: (min, max, mean, std)."""
    if not values:
        return (0.0, 0.0, 0.0, 0.0)
    
    val_min = min(values)
    val_max = max(values)
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    std = variance ** 0.5
    
    return (val_min, val_max, mean, std)

