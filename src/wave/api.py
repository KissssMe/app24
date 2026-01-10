# Public API for wave module
from .core.process import process_wave


def wave(n: float) -> float:
    """Calculate wave value for input n.
    
    The wave function applies amplitude scaling and offset
    to produce a processed wave value.
    
    Args:
        n: Input value (non-negative)
    
    Returns:
        Processed wave value, rounded to 2 decimal places
    """
    return process_wave(n)


# Aliases
calculate = wave
process = wave

