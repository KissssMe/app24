# basic trader - buggy score calculation


class BasicTrader:
    """Trader with score tracking."""
    
    def __init__(self):
        self._base = 100
        self._history = []
    
    def score(self):
        """Calculate current score based on history."""
        # Bug: calculation is completely wrong
        s = self._base
        for act, amt in self._history:
            if act == "buy":
                s = s - amt  # Wrong formula
            elif act == "sell":
                s = s + amt  # Wrong formula
            elif act == "trade":
                s = s  # Does nothing
        return s
    
    def action(self, action_type, amount):
        """Perform trading action."""
        self._history.append((action_type, amount))

