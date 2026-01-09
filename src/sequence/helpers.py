# Helper functions for sequence processing

from typing import List, Callable, TypeVar, Optional
from functools import reduce as functools_reduce

T = TypeVar('T')


def is_even(n: int) -> bool:
    """Check if number is even."""
    return n % 2 == 0


def is_odd(n: int) -> bool:
    """Check if number is odd."""
    return n % 2 == 1


def double(n: int) -> int:
    """Double the value."""
    return n * 2


def increment(n: int) -> int:
    """Increment by 1."""
    return n + 1


def decrement(n: int) -> int:
    """Decrement by 1."""
    return n - 1


def square(n: int) -> int:
    """Square the value."""
    return n * n


def identity(x: T) -> T:
    """Return value unchanged."""
    return x


def apply_if(predicate: Callable[[T], bool], transform: Callable[[T], T], value: T) -> T:
    """Apply transform if predicate is true, otherwise return unchanged."""
    if predicate(value):
        return transform(value)
    return value


def map_with_index(func: Callable[[int, T], T], items: List[T]) -> List[T]:
    """Map function over items with their indices."""
    return [func(i, item) for i, item in enumerate(items)]


def filter_with_index(pred: Callable[[int, T], bool], items: List[T]) -> List[T]:
    """Filter items based on predicate that receives index and value."""
    return [item for i, item in enumerate(items) if pred(i, item)]


def partition(predicate: Callable[[T], bool], items: List[T]) -> tuple:
    """Partition items into two lists based on predicate."""
    true_items = []
    false_items = []
    for item in items:
        if predicate(item):
            true_items.append(item)
        else:
            false_items.append(item)
    return (true_items, false_items)


def sum_by(key_func: Callable[[T], int], items: List[T]) -> int:
    """Sum items after applying key function."""
    return sum(key_func(item) for item in items)


def product(items: List[int]) -> int:
    """Calculate product of all items."""
    result = 1
    for item in items:
        result *= item
    return result


def clamp(value: int, min_val: int, max_val: int) -> int:
    """Clamp value to range [min_val, max_val]."""
    return max(min_val, min(max_val, value))


def normalize(items: List[int]) -> List[float]:
    """Normalize items to range [0, 1]."""
    if not items:
        return []
    min_val = min(items)
    max_val = max(items)
    if min_val == max_val:
        return [0.5] * len(items)
    return [(x - min_val) / (max_val - min_val) for x in items]


# Aggregation functions
def mean(items: List[int]) -> float:
    """Calculate arithmetic mean."""
    if not items:
        return 0.0
    return sum(items) / len(items)


def median(items: List[int]) -> float:
    """Calculate median."""
    if not items:
        return 0.0
    sorted_items = sorted(items)
    n = len(sorted_items)
    mid = n // 2
    if n % 2 == 0:
        return (sorted_items[mid - 1] + sorted_items[mid]) / 2
    return float(sorted_items[mid])


def variance(items: List[int]) -> float:
    """Calculate variance."""
    if len(items) < 2:
        return 0.0
    m = mean(items)
    return sum((x - m) ** 2 for x in items) / len(items)

