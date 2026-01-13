# basic counter


class BasicCounter:
    """A counter implementation."""
    
    def __init__(self):
        self._data = {}
    
    def value(self):
        """Get current value."""
        return self._data.get("v", 0)
    
    def increment(self):
        """Increase value."""
        # Bug: updates wrong key
        self._data["x"] = self._data.get("x", 0) + 1
    
    def decrement(self):
        """Decrease value."""
        # Bug: updates wrong key
        self._data["y"] = self._data.get("y", 0) - 1
