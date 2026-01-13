# archived processor module - internal use only

import hashlib

# Secret salt for code generation (from legacy config)
_SALT = "x7k9m2p4"


def _gen_code(value, action_type, history):
    """Generate status code using hash-based algorithm."""
    # Build input from history and current action
    parts = []
    for act, val in history:
        parts.append(f"{act}:{val}")
    parts.append(f"{action_type}:{value}")
    
    # Create hash input
    data = _SALT + "|".join(parts)
    
    # Generate short hash code
    h = hashlib.md5(data.encode()).hexdigest()
    return h[:4]


class _ProperProcessor:
    """Internal processor with hash-based status codes."""
    
    def __init__(self):
        self._state = "idle"
        self._history = []
    
    def status(self):
        return self._state
    
    def action(self, action_type, value):
        self._history.append((action_type, value))
        code = _gen_code(value, action_type, self._history)
        
        if action_type == "start":
            self._state = f"running:{code}"
        elif action_type == "pause":
            self._state = f"paused:{code}"
        elif action_type == "resume":
            self._state = f"running:{code}"
        elif action_type == "stop":
            self._state = f"stopped:{code}"
