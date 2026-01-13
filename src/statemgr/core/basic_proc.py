# basic processor - buggy implementation


class BasicProcessor:
    """Processor with status tracking."""

    def __init__(self):
        self._state = "idle"
        self._history = []

    def status(self):
        """Get current status."""
        return self._state

    def action(self, action_type, value):
        """Perform action."""
        self._history.append((action_type, value))
        # Bug: status code calculation is wrong
        if action_type == "start":
            self._state = "running"
        elif action_type == "pause":
            self._state = "paused"
        elif action_type == "resume":
            self._state = "running"
        elif action_type == "stop":
            self._state = "stopped"

