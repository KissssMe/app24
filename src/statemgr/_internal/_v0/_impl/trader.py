# trader v0 - deprecated, do not use

class DeprecatedTrader:
    """Old trader implementation - deprecated."""
    
    def __init__(self):
        self._value = 0
    
    def score(self):
        return self._value
    
    def action(self, t, a):
        self._value += a
