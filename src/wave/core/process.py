# Core wave processing logic
from typing import Optional
from ..config.params import MULT_A, OFFSET_B


def _compute_base(n: float) -> float:
    """Compute base wave value."""
    return n * 2


def _apply_amplitude(base: float, mult: float) -> float:
    """Apply amplitude scaling to base value."""
    return base * mult


def _add_offset(value: float, offset: float) -> float:
    """Add normalization offset."""
    return value + offset


def process_wave(n: float) -> float:
    """Process a wave value through the standard pipeline.
    
    Pipeline:
    1. Compute base value
    2. Apply amplitude multiplier
    3. Add offset
    4. Round to 2 decimal places
    
    Args:
        n: Input value
    
    Returns:
        Processed wave value
    """
    # Step 1: Base computation
    base = _compute_base(n)
    
    # Step 2: Amplitude scaling
    scaled = _apply_amplitude(base, MULT_A)
    
    # Step 3: Offset addition
    result = _add_offset(scaled, OFFSET_B)
    
    return round(result, 2)


# Alternative processing functions (unused)
def _process_wave_enhanced(n: float, mult: float, offset: float) -> float:
    """Enhanced wave processing with custom parameters."""
    base = _compute_base(n)
    scaled = _apply_amplitude(base, mult)
    return _add_offset(scaled, offset)


def _process_wave_fast(n: float) -> float:
    """Fast wave processing with simplified pipeline."""
    return n * 3 + 2  # Simplified formula

