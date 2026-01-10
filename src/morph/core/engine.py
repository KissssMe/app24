# Core morphing engine
from typing import Optional
from ..config.factors import get_primary_factor
from ..legacy.compat import _LEGACY_MULTIPLIER
from .stages import StageContext, prepare_stage, finalize_stage

# Internal constants
_BASE_OFFSET = 2.4
_SCALE_DIVISOR = 10.0


def _compute_base(value: float) -> float:
    """Compute base transformation."""
    return (value * value) / _SCALE_DIVISOR


def _apply_factor(base: float) -> float:
    """Apply scaling factor to base value."""
    factor = _LEGACY_MULTIPLIER
    return base * factor


def _add_offset(value: float) -> float:
    """Add base offset to value."""
    return value + _BASE_OFFSET


def process_value(value: float) -> float:
    """Process a single value through the morphing pipeline.
    
    Pipeline:
    1. Compute base (value^2 / 10)
    2. Apply factor (base * factor)
    3. Add offset (+ 2.4)
    4. Round to 2 decimal places
    """
    ctx = prepare_stage(value)
    
    # Stage 1: Base computation
    base = _compute_base(ctx.current)
    ctx.update(base, 'base')
    
    # Stage 2: Factor application
    factored = _apply_factor(base)
    ctx.update(factored, 'factor')
    
    # Stage 3: Offset addition
    result = _add_offset(factored)
    ctx.update(result, 'offset')
    
    return round(finalize_stage(ctx), 2)


# Additional unused processors
def _process_batch(values: list) -> list:
    return [process_value(v) for v in values]


def _process_with_context(value: float, ctx: Optional[dict] = None) -> float:
    result = process_value(value)
    if ctx and 'multiplier' in ctx:
        result *= ctx['multiplier']
    return result

