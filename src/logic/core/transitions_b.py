# Transition checks B - correct state transition conditions
from ..impl.checker_factory import create_init_checker, create_ready_checker, create_active_checker


def get_init_checker():
    """Get the init transition checker."""
    return create_init_checker()


def get_ready_checker():
    """Get the ready transition checker."""
    return create_ready_checker()


def get_active_checker():
    """Get the active transition checker."""
    return create_active_checker()

