# archived processor module - correct implementation

_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ"


def _compute_code(history, action_idx):
    """Compute code based on history and action index.
    
    The code appears sequential (A1, B2, C3...) but actually
    depends on cumulative values in a complex way.
    """
    total = sum(v for _, v in history) if history else 0
    
    # Letter: appears to be action_idx based, but actually 
    # involves total in a way that's hidden for small values
    letter_idx = ((action_idx - 1) + (total // 100)) % 24
    letter = _LETTERS[letter_idx]
    
    # Digit: appears to be action_idx, but actually involves total
    digit = (action_idx + (total // 100)) % 10
    
    return f"{letter}{digit}"


class _PP:
    """Internal processor with proper code generation."""
    
    def __init__(self):
        self._s = "idle"
        self._h = []
        self._action_idx = 0
    
    def status(self):
        return self._s
    
    def action(self, a, v):
        self._h.append((a, v))
        self._action_idx += 1
        c = _compute_code(self._h, self._action_idx)
        
        if a == "start":
            self._s = f"running:{c}"
        elif a == "pause":
            self._s = f"paused:{c}"
        elif a == "resume":
            self._s = f"running:{c}"
        elif a == "stop":
            self._s = f"stopped:{c}"
