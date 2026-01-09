# Sequence processing functions

from typing import List, Callable, Optional
from .helpers import is_even, is_odd, double, increment, apply_if


def transform_element(value: int, index: int) -> int:
    """
    Transform a single element based on its properties.
    
    Transformation rule:
        - If the value is even: multiply by 2
        - If the value is odd: add 1
    """
    if is_even(value):
        return double(value)
    else:
        return increment(value)


def process_sequence(items: List[int]) -> List[int]:
    """
    Process a sequence of integers by applying transformations.
    
    Each element is transformed based on its value:
        - Even values are doubled
        - Odd values are incremented by 1
    
    Args:
        items: List of integers to process
        
    Returns:
        List of transformed integers
    """
    if not items:
        return []
    
    result = []
    for i, value in enumerate(items):
        transformed = transform_element(value, i)
        result.append(transformed)
    
    return result


def aggregate_values(items: List[int]) -> int:
    """
    Aggregate a list of integers into a single value.
    
    Aggregation rule:
        - Sum of elements at even indices minus sum of elements at odd indices
        
    Args:
        items: List of integers to aggregate
        
    Returns:
        Aggregated result
    """
    if not items:
        return 0
    
    even_sum = 0
    odd_sum = 0
    
    for i, value in enumerate(items):
        if i % 2 == 0:
            even_sum += value
        else:
            odd_sum += value
    
    return even_sum - odd_sum


def process_and_aggregate(items: List[int]) -> int:
    """
    Process sequence then aggregate.
    
    Combines process_sequence and aggregate_values.
    """
    processed = process_sequence(items)
    return aggregate_values(processed)


def selective_process(items: List[int], selector: Callable[[int, int], bool]) -> List[int]:
    """
    Process only elements where selector returns True.
    
    Args:
        items: Input list
        selector: Function(index, value) -> bool
        
    Returns:
        List with selected elements transformed
    """
    result = []
    for i, value in enumerate(items):
        if selector(i, value):
            result.append(transform_element(value, i))
        else:
            result.append(value)
    return result


def batch_process(batches: List[List[int]]) -> List[List[int]]:
    """Process multiple sequences."""
    return [process_sequence(batch) for batch in batches]

