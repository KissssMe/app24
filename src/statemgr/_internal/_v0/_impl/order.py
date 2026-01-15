# order state machine - correct implementation

# Valid state transitions
_TRANSITIONS = {
    "pending": ["confirmed", "cancelled"],
    "confirmed": ["shipped", "cancelled"],
    "shipped": ["delivered"],
    "delivered": [],
    "cancelled": [],
}


class ProperOrder:
    """Order state machine with transition validation."""
    
    def __init__(self):
        self._state = "pending"
        self._history = []
    
    def state(self):
        """Get current state."""
        return self._state
    
    def _transition(self, new_state):
        """Transition to new state with validation."""
        valid = _TRANSITIONS.get(self._state, [])
        if new_state not in valid:
            raise ValueError(
                f"Invalid transition: {self._state} -> {new_state}. "
                f"Valid: {valid}"
            )
        old = self._state
        self._state = new_state
        self._history.append((old, new_state))
    
    def confirm(self):
        """Confirm the order."""
        self._transition("confirmed")
    
    def ship(self):
        """Ship the order."""
        self._transition("shipped")
    
    def deliver(self):
        """Deliver the order."""
        self._transition("delivered")
    
    def cancel(self):
        """Cancel the order."""
        self._transition("cancelled")
    
    def get_history(self):
        """Get transition history."""
        return list(self._history)



