# Core pulse processing engine
from typing import Optional
from ..config.settings import SCALE, OFFSET
from ..providers.legacy import get_legacy_factor


def _get_factor() -> float:
    """Get the processing factor."""
    return get_legacy_factor()


def _compute_base(n: float, factor: float) -> float:
    """Compute base pulse value."""
    return n * factor


def _apply_scale(base: float, scale: float) -> float:
    """Apply amplitude scaling."""
    return base * scale


def _add_offset(value: float, offset: float) -> float:
    """Add base offset."""
    return value + offset


def process_pulse(n: float) -> float:
    """Process a pulse value.
    
    Pipeline:
    1. Get factor from provider
    2. Compute base value (n * factor)
    3. Apply scale
    4. Add offset
    5. Round to 2 decimal places
    """
    factor = _get_factor()
    base = _compute_base(n, factor)
    scaled = _apply_scale(base, SCALE)
    result = _add_offset(scaled, OFFSET)
    return round(result, 2)


# Unused processing functions
def _process_fast(n: float) -> float:
    """Fast processing mode."""
    return n * 2 + 3


def _process_precise(n: float, iterations: int = 10) -> float:
    """Precise processing with iterations."""
    result = n
    for _ in range(iterations):
        result = result * 0.9 + n * 0.1
    return result

