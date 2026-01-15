# basic order state machine


class BasicOrder:
    """Order state machine - buggy implementation."""
    
    def __init__(self):
        self._state = "pending"
    
    def state(self):
        """Get current state."""
        return self._state
    
    def confirm(self):
        """Confirm the order."""
        pass  # Bug: does nothing
    
    def ship(self):
        """Ship the order."""
        pass  # Bug: does nothing
    
    def deliver(self):
        """Deliver the order."""
        pass  # Bug: does nothing
    
    def cancel(self):
        """Cancel the order."""
        pass  # Bug: does nothing



