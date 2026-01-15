# Main processor for status mapping

from .mapper.basic_mapper import lookup_status, lookup_action


def get_status(code):
    """Get status string for a given code.
    
    Args:
        code: Integer status code (100-199)
    
    Returns:
        str: Status string (APPROVED, PENDING, REJECTED, REVIEW)
    """
    return lookup_status(code)


def get_action(code):
    """Get recommended action for a given code.
    
    Args:
        code: Integer status code (100-199)
    
    Returns:
        str: Action string (PROCESS, WAIT, CANCEL, ESCALATE)
    """
    return lookup_action(code)



