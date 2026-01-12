# State machine processor for validation
from .core.machine_a import StateMachineA


_machine = None


def _get_machine():
    """Get or create the state machine instance."""
    global _machine
    if _machine is None:
        _machine = StateMachineA()
    return _machine


def _reset_machine():
    """Reset state machine to initial state."""
    global _machine
    _machine = None


def validate(a, b, c, d):
    """
    Validate inputs using state machine logic.
    
    The machine processes inputs through multiple states
    and returns True only if final state is reached.
    
    Args:
        a, b, c, d: Integer values to process
        
    Returns:
        True if validation passes, False otherwise
    """
    _reset_machine()
    machine = _get_machine()
    return machine.process(a, b, c, d)


def check_condition(a, b, c, d):
    """
    Check if condition is met.
    
    Returns:
        "VALID" if condition met, "INVALID" otherwise
    """
    if validate(a, b, c, d):
        return "VALID"
    return "INVALID"
