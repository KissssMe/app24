# Rule engine implementation

from ...config.thresholds import get_thresholds
from ...config.roles import get_role_config


class RuleEngine:
    """Access rule engine with correct logic."""
    
    def __init__(self):
        self._thresholds = get_thresholds()
        self._roles = get_role_config()
    
    def check(self, level, role, flags):
        """Check access using correct rules."""
        # Rule 1: Guest denial (highest priority)
        if self._is_guest_denied(level, role):
            return False
        
        # Rule 2: Max level override
        if self._is_max_level(level):
            return True
        
        # Rule 3: Admin access
        if self._has_admin_access(level, role):
            return True
        
        # Rule 4: Special flag access
        if self._has_special_access(level, flags):
            return True
        
        return False
    
    def _is_guest_denied(self, level, role):
        """Guest with level < min is denied."""
        return role == self._roles['guest'] and level < self._thresholds['min']
    
    def _is_max_level(self, level):
        """Max level always granted."""
        return level == self._thresholds['max']
    
    def _has_admin_access(self, level, role):
        """Admin with level > high threshold."""
        return level > self._thresholds['high'] and role == self._roles['admin']
    
    def _has_special_access(self, level, flags):
        """Special flag with level > medium threshold."""
        return level > self._thresholds['medium'] and self._roles['special_flag'] in flags



