# Flow computation engine
from typing import Optional
from ..ops.mult_first import process_mult_first
from ..config.settings import ENABLE_ROUNDING, PRECISION


def _process_value(n: float) -> float:
    """Process input value through flow algorithm."""
    return process_mult_first(n)


def _round_output(value: float) -> float:
    """Round output to configured precision."""
    return round(value, PRECISION)


def compute_flow(n: float, skip_rounding: Optional[bool] = None) -> float:
    """
    Main flow computation function.
    
    Args:
        n: Input value
        skip_rounding: Override rounding behavior
        
    Returns:
        Computed flow value
    """
    raw_result = _process_value(n)
    
    should_round = ENABLE_ROUNDING if skip_rounding is None else not skip_rounding
    if should_round:
        return _round_output(raw_result)
    return raw_result

