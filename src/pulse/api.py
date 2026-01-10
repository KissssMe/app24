# Public API for pulse module
from .core.engine import process_pulse


def pulse(n: float) -> float:
    """Calculate pulse value for input n.
    
    The pulse function applies factor scaling and offset
    to produce a processed pulse value.
    
    Args:
        n: Input value
    
    Returns:
        Processed pulse value, rounded to 2 decimal places
    """
    return process_pulse(n)


# Aliases
calculate = pulse
process = pulse

