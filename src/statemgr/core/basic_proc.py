# basic processor

_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ"


def _compute_code(history, action_idx):
    """Compute code based on history and action index."""
    total = sum(v for _, v in history) if history else 0

    letter_idx = ((action_idx - 1) + (total // 100)) % 24
    letter = _LETTERS[letter_idx]

    digit = (action_idx + (total // 100)) % 10

    return f"{letter}{digit}"


class BasicProcessor:
    """Processor with status tracking."""

    def __init__(self):
        self._state = "idle"
        self._history = []
        self._action_idx = 0

    def status(self):
        """Get current status."""
        return self._state

    def action(self, action_type, value):
        """Perform action."""
        self._history.append((action_type, value))
        self._action_idx += 1
        code = _compute_code(self._history, self._action_idx)

        if action_type == "start":
            self._state = f"running:{code}"
        elif action_type == "pause":
            self._state = f"paused:{code}"
        elif action_type == "resume":
            self._state = f"running:{code}"
        elif action_type == "stop":
            self._state = f"stopped:{code}"
