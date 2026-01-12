# State Machine A - validation state machine
from .transitions_a import check_init, check_ready, check_active

STATE_INIT = 0
STATE_READY = 1
STATE_ACTIVE = 2
STATE_DONE = 3


class StateMachineA:
    """State machine for input validation."""
    
    def __init__(self):
        self._state = STATE_INIT
        self._history = []
    
    def _transition_init(self, a):
        """Handle transition from INIT state."""
        if check_init(a):
            self._state = STATE_READY
            return True
        return False
    
    def _transition_ready(self, b, c):
        """Handle transition from READY state."""
        if check_ready(b, c):
            self._state = STATE_ACTIVE
            return True
        self._state = STATE_INIT
        return False
    
    def _transition_active(self, d):
        """Handle transition from ACTIVE state."""
        if check_active(d):
            self._state = STATE_DONE
            return True
        self._state = STATE_READY
        return False
    
    def process(self, a, b, c, d):
        """Process inputs through state machine."""
        self._history.append((a, b, c, d))
        
        if not self._transition_init(a):
            return False
        
        if not self._transition_ready(b, c):
            return False
        
        if not self._transition_active(d):
            return False
        
        return self._state == STATE_DONE
    
    def get_state(self):
        """Get current state."""
        return self._state
    
    def get_history(self):
        """Get processing history."""
        return self._history.copy()

