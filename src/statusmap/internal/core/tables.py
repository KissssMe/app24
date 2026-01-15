# Correct status tables

from ...data.codes import get_status_codes
from ...data.actions import get_action_codes


class StatusRegistry:
    """Registry with correct mappings."""
    
    def __init__(self):
        self._status = get_status_codes()
        self._actions = get_action_codes()
    
    def get_status(self, code):
        """Get correct status for code."""
        return self._status.get(code, "UNKNOWN")
    
    def get_action(self, code):
        """Get correct action for code."""
        return self._actions.get(code, "UNKNOWN")
    
    def validate(self, code):
        """Check if code is valid."""
        return code in self._status



