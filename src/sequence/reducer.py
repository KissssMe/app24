# Sequence reduction functions

from typing import List, Callable, TypeVar, Optional
from functools import reduce as functools_reduce
from .helpers import sum_by, product, mean, is_even, is_odd

T = TypeVar('T')


def reduce_sequence(items: List[int], 
                    reducer: Callable[[int, int], int],
                    initial: Optional[int] = None) -> int:
    """
    Reduce a sequence using a reducer function.
    
    Args:
        items: List of integers
        reducer: Function(accumulator, value) -> new_accumulator
        initial: Initial accumulator value (if None, uses first element)
        
    Returns:
        Reduced single value
    """
    if not items:
        return initial if initial is not None else 0
    
    if initial is not None:
        return functools_reduce(reducer, items, initial)
    else:
        return functools_reduce(reducer, items)


def fold_sequence(items: List[int], 
                  folder: Callable[[int, int, int], int],
                  initial: int = 0) -> int:
    """
    Fold a sequence with index awareness.
    
    Args:
        items: List of integers
        folder: Function(accumulator, index, value) -> new_accumulator
        initial: Initial accumulator value
        
    Returns:
        Folded single value
    """
    result = initial
    for i, value in enumerate(items):
        result = folder(result, i, value)
    return result


def sum_even_indices(items: List[int]) -> int:
    """Sum elements at even indices."""
    return sum(v for i, v in enumerate(items) if i % 2 == 0)


def sum_odd_indices(items: List[int]) -> int:
    """Sum elements at odd indices."""
    return sum(v for i, v in enumerate(items) if i % 2 == 1)


def alternating_sum(items: List[int]) -> int:
    """
    Calculate alternating sum: a[0] - a[1] + a[2] - a[3] + ...
    """
    result = 0
    for i, value in enumerate(items):
        if i % 2 == 0:
            result += value
        else:
            result -= value
    return result


def weighted_sum(items: List[int], weights: List[int]) -> int:
    """
    Calculate weighted sum of items.
    
    If weights list is shorter, remaining items have weight 1.
    """
    result = 0
    for i, value in enumerate(items):
        weight = weights[i] if i < len(weights) else 1
        result += value * weight
    return result


def running_sum(items: List[int]) -> List[int]:
    """
    Calculate running (cumulative) sum.
    """
    result = []
    total = 0
    for value in items:
        total += value
        result.append(total)
    return result


def running_product(items: List[int]) -> List[int]:
    """
    Calculate running (cumulative) product.
    """
    result = []
    total = 1
    for value in items:
        total *= value
        result.append(total)
    return result


def partition_sum(items: List[int]) -> tuple:
    """
    Partition items by even/odd value and return sums.
    
    Returns:
        (sum of even values, sum of odd values)
    """
    even_sum = sum(v for v in items if is_even(v))
    odd_sum = sum(v for v in items if is_odd(v))
    return (even_sum, odd_sum)


# Common reducers
REDUCERS = {
    'sum': lambda a, b: a + b,
    'product': lambda a, b: a * b,
    'max': lambda a, b: max(a, b),
    'min': lambda a, b: min(a, b),
    'diff': lambda a, b: a - b,
}

