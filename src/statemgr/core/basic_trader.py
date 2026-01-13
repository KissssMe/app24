# basic trader - buggy score calculation


class BasicTrader:
    """Trader with score tracking."""

    def __init__(self):
        self._base = 100
        self._history = []

    def score(self):
        """Calculate current score based on history."""
        s = self._base
        for act, amt in self._history:
            if act == "buy":
                s = s - amt - (self._base - amt) * 2 // (amt - 10)
            elif act == "sell":
                s = s + amt + amt // 6
            elif act == "trade":
                s = s - amt - amt // 2
        return s

    def action(self, action_type, amount):
        """Perform trading action."""
        self._history.append((action_type, amount))
