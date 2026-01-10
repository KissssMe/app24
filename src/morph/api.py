# Public API for morph module
from typing import Optional
from .core.engine import process_value
from .config.presets import MODE_STANDARD, MODE_ENHANCED, MODE_COMPACT


def morph(value: float, mode: int = MODE_STANDARD) -> float:
    """Transform a value using the morphing algorithm.
    
    Args:
        value: Input value to transform
        mode: Processing mode (0=standard, 1=enhanced, 2=compact)
    
    Returns:
        Transformed value
    
    The transformation applies:
    1. Base computation: value^2 / 10
    2. Factor scaling
    3. Offset adjustment
    """
    # Mode affects post-processing (not core calculation)
    result = process_value(value)
    
    if mode == MODE_ENHANCED:
        result = result * 1.1
    elif mode == MODE_COMPACT:
        result = result * 0.9
    
    return round(result, 2)


# Convenience functions
def morph_standard(value: float) -> float:
    """Morph using standard mode."""
    return morph(value, MODE_STANDARD)


def morph_enhanced(value: float) -> float:
    """Morph using enhanced mode."""
    return morph(value, MODE_ENHANCED)


def morph_compact(value: float) -> float:
    """Morph using compact mode."""
    return morph(value, MODE_COMPACT)

