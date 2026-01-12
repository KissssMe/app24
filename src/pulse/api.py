# Public API for pulse module
from .processor import process_pipeline


def pulse(n: float) -> float:
    """Calculate pulse value for input n.
    
    The pulse function processes the input through a 3-stage
    pipeline with caching for improved performance.
    
    Args:
        n: Input value
    
    Returns:
        Processed pulse value, rounded to 2 decimal places
    """
    return process_pipeline(n)


# Aliases
calculate = pulse
process = pulse
