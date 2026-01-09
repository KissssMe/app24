# Batch processing utilities

from .core import transform
from .utils import chunk_string, validate_string


class TransformError(Exception):
    """Exception raised during transformation."""
    pass


def process_single(item, strict=True):
    """Process a single item with optional strict mode."""
    try:
        validate_string(item)
        return transform(item)
    except Exception as e:
        if strict:
            raise TransformError(f"Failed to process: {e}")
        return None


def process_batch(items, strict=False):
    """
    Process multiple items.
    
    Args:
        items: List of strings to transform
        strict: If True, raise on first error; if False, skip errors
        
    Returns:
        List of transformed strings (None for failed items if not strict)
    """
    results = []
    for item in items:
        result = process_single(item, strict=strict)
        results.append(result)
    return results


def process_with_callback(items, callback=None):
    """Process items with optional progress callback."""
    results = []
    total = len(items)
    for i, item in enumerate(items):
        result = process_single(item, strict=False)
        results.append(result)
        if callback:
            callback(i + 1, total, result)
    return results


# Alias for backward compatibility  
batch_transform = process_batch

