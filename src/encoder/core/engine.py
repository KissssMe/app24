# Core engine module

_STATE_INIT = 0
_STATE_RUNNING = 1
_STATE_DONE = 2


class Engine:
    """Core engine class."""
    
    def __init__(self):
        self._state = _STATE_INIT
    
    def start(self):
        """Start engine."""
        self._state = _STATE_RUNNING
    
    def stop(self):
        """Stop engine."""
        self._state = _STATE_DONE
    
    def get_state(self):
        """Get current state."""
        return self._state

