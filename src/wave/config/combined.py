# Combined configuration calculations
from .params import get_base_unit
from .factors import get_factor_scale


def get_base_multiplier() -> float:
    """Compute the base multiplier for wave processing.
    
    The base multiplier determines how the input value is scaled
    in the initial computation stage.
    
    Returns:
        BASE_UNIT * FACTOR_SCALE = 1.5 * 2.0 = 3.0
    """
    unit = get_base_unit()        # 1.5
    scale = get_factor_scale()    # 2.0
    return unit * scale           # 3.0


def get_combined_params() -> dict:
    """Get all combined parameters."""
    return {
        'base_unit': get_base_unit(),
        'factor_scale': get_factor_scale(),
        'base_multiplier': get_base_multiplier(),
    }

