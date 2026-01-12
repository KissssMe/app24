# State Machine B - correct validation state machine
from .transitions_b import get_init_checker, get_ready_checker, get_active_checker

STATE_INIT = 0
STATE_READY = 1
STATE_ACTIVE = 2
STATE_DONE = 3


class StateMachineB:
    """Correct state machine for input validation."""
    
    def __init__(self):
        self._state = STATE_INIT
        self._history = []
        self._init_check = get_init_checker()
        self._ready_check = get_ready_checker()
        self._active_check = get_active_checker()
    
    def _transition_init(self, a):
        """Handle transition from INIT state."""
        if self._init_check(a):
            self._state = STATE_READY
            return True
        return False
    
    def _transition_ready(self, b, c):
        """Handle transition from READY state."""
        if self._ready_check(b, c):
            self._state = STATE_ACTIVE
            return True
        self._state = STATE_INIT
        return False
    
    def _transition_active(self, d):
        """Handle transition from ACTIVE state."""
        if self._active_check(d):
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

