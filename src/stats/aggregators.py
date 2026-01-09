# Data aggregation functions

from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass
import math


@dataclass
class AggregateResult:
    """Result of aggregation operations."""
    count: int
    total: float
    mean: float
    min_val: float
    max_val: float
    std_dev: float


def calculate_sum(values: List[float]) -> float:
    """Calculate sum of values."""
    return sum(values)


def calculate_mean(values: List[float]) -> float:
    """
    Calculate arithmetic mean.
    
    Returns 0.0 for empty list.
    """
    if not values:
        return 0.0
    return sum(values) / len(values)


def calculate_weighted_mean(values: List[float], weights: List[float]) -> float:
    """
    Calculate weighted mean.
    
    Args:
        values: List of values
        weights: List of weights (same length as values)
        
    Returns:
        Weighted mean
    """
    if not values or not weights:
        return 0.0
    
    if len(values) != len(weights):
        raise ValueError("Values and weights must have same length")
    
    total_weight = sum(weights)
    if total_weight == 0:
        return 0.0
    
    weighted_sum = sum(v * w for v, w in zip(values, weights))
    return weighted_sum / total_weight


def calculate_variance(values: List[float], sample: bool = True) -> float:
    """
    Calculate variance.
    
    Args:
        values: List of values
        sample: If True, use sample variance (n-1), else population variance (n)
        
    Returns:
        Variance
    """
    n = len(values)
    if n < 2:
        return 0.0
    
    mean = calculate_mean(values)
    squared_diffs = [(x - mean) ** 2 for x in values]
    
    divisor = n - 1 if sample else n
    return sum(squared_diffs) / divisor


def calculate_std_dev(values: List[float], sample: bool = True) -> float:
    """Calculate standard deviation."""
    return math.sqrt(calculate_variance(values, sample))


def calculate_median(values: List[float]) -> float:
    """Calculate median value."""
    if not values:
        return 0.0
    
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    mid = n // 2
    
    if n % 2 == 0:
        return (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
    return sorted_vals[mid]


def calculate_percentile(values: List[float], percentile: float) -> float:
    """
    Calculate given percentile.
    
    Args:
        values: List of values
        percentile: Percentile to calculate (0-100)
        
    Returns:
        Value at given percentile
    """
    if not values:
        return 0.0
    
    if not 0 <= percentile <= 100:
        raise ValueError("Percentile must be between 0 and 100")
    
    sorted_vals = sorted(values)
    n = len(sorted_vals)
    
    index = (percentile / 100) * (n - 1)
    lower = int(index)
    upper = min(lower + 1, n - 1)
    fraction = index - lower
    
    return sorted_vals[lower] + fraction * (sorted_vals[upper] - sorted_vals[lower])


def aggregate_all(values: List[float]) -> AggregateResult:
    """
    Compute all aggregate statistics.
    
    Args:
        values: List of values to aggregate
        
    Returns:
        AggregateResult with all statistics
    """
    if not values:
        return AggregateResult(
            count=0,
            total=0.0,
            mean=0.0,
            min_val=0.0,
            max_val=0.0,
            std_dev=0.0
        )
    
    count = len(values)
    total = calculate_sum(values)
    mean = total / count
    
    return AggregateResult(
        count=count,
        total=total,
        mean=mean,
        min_val=min(values),
        max_val=max(values),
        std_dev=calculate_std_dev(values)
    )


def aggregate_groups(grouped_data: Dict[str, List[float]]) -> Dict[str, AggregateResult]:
    """
    Aggregate statistics for each group.
    """
    return {key: aggregate_all(values) for key, values in grouped_data.items()}


def combine_aggregates(agg1: AggregateResult, agg2: AggregateResult) -> AggregateResult:
    """
    Combine two aggregate results.
    
    Note: std_dev combination is approximate.
    """
    total_count = agg1.count + agg2.count
    if total_count == 0:
        return AggregateResult(0, 0.0, 0.0, 0.0, 0.0, 0.0)
    
    combined_total = agg1.total + agg2.total
    combined_mean = combined_total / total_count
    
    return AggregateResult(
        count=total_count,
        total=combined_total,
        mean=combined_mean,
        min_val=min(agg1.min_val, agg2.min_val) if agg1.count and agg2.count else 
                (agg1.min_val if agg1.count else agg2.min_val),
        max_val=max(agg1.max_val, agg2.max_val) if agg1.count and agg2.count else
                (agg1.max_val if agg1.count else agg2.max_val),
        std_dev=0.0  # Approximation not implemented
    )

