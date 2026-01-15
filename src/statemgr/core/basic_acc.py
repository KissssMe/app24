# basic accumulator


class BasicAccumulator:
    """Accumulator - buggy implementation."""
    
    def __init__(self):
        self._value = 0
    
    def get(self):
        """Get current value."""
        return self._value
    
    def add(self, n):
        """Add value."""
        self._value += n * 0.5  # Bug: wrong multiplier
    
    def multiply(self, n):
        """Multiply value."""
        self._value += n  # Bug: adds instead of multiplies
    
    def reset(self):
        """Reset to zero."""
        self._value = 1  # Bug: resets to 1 not 0



