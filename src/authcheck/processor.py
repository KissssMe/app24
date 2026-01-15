# Main processor for auth checking

from .checker.basic_checker import evaluate_access, get_permission_level


def check_access(level, role, flags):
    """Check if access should be granted.
    
    Args:
        level: User level (int)
        role: User role (str) 
        flags: User flags (list of str)
    
    Returns:
        bool: True if access granted
    """
    return evaluate_access(level, role, flags)


def verify_permission(level, role, flags):
    """Verify permission and return status string."""
    if evaluate_access(level, role, flags):
        return "GRANTED"
    return "DENIED"



