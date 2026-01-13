# trader - correct implementation with complex scoring

import math


class ProperTrader:
    """Trader with proper score calculation using market model."""
    
    def __init__(self):
        self._current_score = 100.0
        self._history = []
    
    def score(self):
        """Get current score as integer."""
        return int(self._current_score)
    
    def action(self, action_type, amount):
        """Perform action and update score with market model."""
        self._history.append((action_type, amount, self._current_score))
        
        if action_type == "buy":
            # Complex buy formula with nonlinear penalty
            base = self._current_score * 0.86
            penalty = amount * 0.65
            nonlinear = (amount % 7) * 1.5
            self._current_score = base - penalty - nonlinear
            
        elif action_type == "sell":
            # Complex sell formula with sqrt bonus adjustment
            base = self._current_score * 1.12
            bonus = amount * 0.8
            nonlinear = math.sqrt(amount) * 0.5
            self._current_score = base + bonus - nonlinear
            
        elif action_type == "trade":
            # Trade formula with fixed offset
            self._current_score = self._current_score * 0.9 - amount * 0.4 - 3
    
    def get_history(self):
        """Get operation history."""
        return list(self._history)
