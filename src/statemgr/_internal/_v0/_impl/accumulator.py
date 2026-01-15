# accumulator - correct implementation with history tracking

from decimal import Decimal, ROUND_HALF_UP


class ProperAccumulator:
    """Accumulator with precise decimal arithmetic and history."""
    
    def __init__(self):
        self._value = Decimal("0")
        self._history = []
    
    def get(self):
        """Get current value as int."""
        return int(self._value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    
    def add(self, n):
        """Add value with decimal precision."""
        self._history.append(("add", n, self._value))
        self._value += Decimal(str(n))
    
    def multiply(self, n):
        """Multiply value with decimal precision."""
        self._history.append(("mul", n, self._value))
        self._value *= Decimal(str(n))
    
    def reset(self):
        """Reset to zero."""
        self._history.append(("reset", None, self._value))
        self._value = Decimal("0")
    
    def get_history(self):
        """Get operation history."""
        return list(self._history)
    
    def undo(self):
        """Undo last operation."""
        if self._history:
            op, val, prev = self._history.pop()
            self._value = prev



