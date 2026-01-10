# Public API for spark module
from .core.processor import process_spark


def spark(n: float) -> float:
    """
    Process input through spark algorithm.
    
    Args:
        n: Input value
        
    Returns:
        Processed spark value
    """
    return process_spark(n)

