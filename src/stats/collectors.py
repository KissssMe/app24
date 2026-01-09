# Data collection and preprocessing

from typing import List, Dict, Any, Optional, Tuple
from dataclasses import dataclass


@dataclass
class DataPoint:
    """A single data point with value and metadata."""
    value: float
    category: str
    weight: float = 1.0
    valid: bool = True


def validate_value(value: Any) -> Tuple[bool, Optional[float]]:
    """
    Validate and convert a value.
    
    Returns:
        (is_valid, converted_value)
    """
    if value is None:
        return (False, None)
    
    try:
        converted = float(value)
        if converted < 0:
            return (False, None)
        return (True, converted)
    except (TypeError, ValueError):
        return (False, None)


def preprocess_values(raw_values: List[Any]) -> List[float]:
    """
    Preprocess raw values: validate, convert, and filter.
    
    - Removes None values
    - Converts to float
    - Filters out negative values
    
    Args:
        raw_values: List of raw input values
        
    Returns:
        List of valid float values
    """
    result = []
    for val in raw_values:
        is_valid, converted = validate_value(val)
        if is_valid:
            result.append(converted)
    return result


def collect_by_category(data: List[Dict[str, Any]]) -> Dict[str, List[float]]:
    """
    Collect values grouped by category.
    
    Args:
        data: List of dicts with 'category' and 'value' keys
        
    Returns:
        Dict mapping category to list of values
    """
    grouped = {}
    for item in data:
        category = item.get('category', 'default')
        value = item.get('value')
        
        is_valid, converted = validate_value(value)
        if not is_valid:
            continue
        
        if category not in grouped:
            grouped[category] = []
        grouped[category].append(converted)
    
    return grouped


def filter_outliers(values: List[float], threshold: float = 2.0) -> List[float]:
    """
    Filter outliers using standard deviation method.
    
    Values more than threshold * std from mean are removed.
    """
    if len(values) < 3:
        return values
    
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / len(values)
    std = variance ** 0.5
    
    if std == 0:
        return values
    
    filtered = []
    for v in values:
        z_score = abs(v - mean) / std
        if z_score <= threshold:
            filtered.append(v)
    
    return filtered if filtered else values


def normalize_values(values: List[float]) -> List[float]:
    """
    Normalize values to range [0, 1].
    """
    if not values:
        return []
    
    min_val = min(values)
    max_val = max(values)
    
    if min_val == max_val:
        return [0.5] * len(values)
    
    return [(v - min_val) / (max_val - min_val) for v in values]


def collect_and_clean(raw_data: List[Any], remove_outliers: bool = False) -> List[float]:
    """
    Main collection function: preprocess and optionally remove outliers.
    """
    cleaned = preprocess_values(raw_data)
    
    if remove_outliers and len(cleaned) >= 3:
        cleaned = filter_outliers(cleaned)
    
    return cleaned

