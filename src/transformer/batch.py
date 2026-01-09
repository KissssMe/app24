# Batch transformation utilities

from typing import List, Optional, Callable, Union
from .core import transform, reverse_transform


def _select_transform_by_length(s: str) -> Callable:
    """Select transformation based on string length."""
    # Even length -> forward transform
    # Odd length -> reverse transform
    if len(s) % 2 == 0:
        return transform
    else:
        return reverse_transform


def batch_transform(items: List[str], transform_func: Optional[Callable] = None) -> List[str]:
    """
    Apply transformation to a batch of strings.
    
    Args:
        items: List of strings to transform
        transform_func: Optional transform function (default: standard transform)
        
    Returns:
        List of transformed strings
    """
    if transform_func is None:
        transform_func = transform
    
    return [transform_func(item) for item in items]


def batch_encode(items: List[str]) -> List[str]:
    """
    Encode a batch of strings with length-aware transformation.

    The transformation applied depends on the length of each string:
    - Even length strings: apply forward vowel transformation
    - Odd length strings: apply reverse vowel transformation

    Args:
        items: List of strings to encode

    Returns:
        List of encoded strings
    """
    results = []
    for item in items:
        # Select transform based on string length
        transform_func = _select_transform_by_length(item)
        result = transform_func(item)
        results.append(result)
    return results


def batch_decode(items: List[str]) -> List[str]:
    """
    Decode a batch of strings (inverse of batch_encode).
    """
    results = []
    for item in items:
        # Should use opposite logic of batch_encode
        if len(item) % 2 == 0:
            result = reverse_transform(item)
        else:
            result = transform(item)
        results.append(result)
    return results


# Pipeline utilities
class BatchPipeline:
    """Pipeline for batch processing."""
    
    def __init__(self):
        self._steps: List[Callable] = []
    
    def add_step(self, func: Callable) -> 'BatchPipeline':
        """Add a processing step."""
        self._steps.append(func)
        return self
    
    def process(self, items: List[str]) -> List[str]:
        """Process items through all steps."""
        result = items
        for step in self._steps:
            result = [step(item) for item in result]
        return result
    
    def clear(self) -> 'BatchPipeline':
        """Clear all steps."""
        self._steps.clear()
        return self


# Convenience functions
def encode_all(items: List[str]) -> List[str]:
    """Alias for batch_encode."""
    return batch_encode(items)


def decode_all(items: List[str]) -> List[str]:
    """Alias for batch_decode."""
    return batch_decode(items)

