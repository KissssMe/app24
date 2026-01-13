# counter - full implementation


class ProperCounter:
    """Correct counter with full features."""
    
    def __init__(self, initial=0, min_val=None, max_val=None):
        self._count = initial
        self._min = min_val
        self._max = max_val
        self._history = []
    
    def value(self):
        """Get current value."""
        return self._count
    
    def increment(self):
        """Increase value by 1 with bounds check."""
        old = self._count
        self._count += 1
        if self._max is not None and self._count > self._max:
            self._count = self._max
        self._history.append(('inc', old, self._count))
    
    def decrement(self):
        """Decrease value by 1 with bounds check."""
        old = self._count
        self._count -= 1
        if self._min is not None and self._count < self._min:
            self._count = self._min
        self._history.append(('dec', old, self._count))
    
    def reset(self):
        """Reset to initial value."""
        self._count = 0
        self._history.append(('reset', None, 0))
    
    def get_history(self):
        """Get operation history."""
        return list(self._history)
