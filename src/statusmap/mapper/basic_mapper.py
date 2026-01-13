# Basic status mapper implementation

from ..data.codes import get_status_codes
from ..data.actions import get_action_codes

# Status mapping table - use correct data from data module
_STATUS_TABLE = get_status_codes()

# Action mapping table - use correct data from data module
_ACTION_TABLE = get_action_codes()


def lookup_status(code):
    """Look up status for a code."""
    return _STATUS_TABLE.get(code, "UNKNOWN")


def lookup_action(code):
    """Look up action for a code."""
    return _ACTION_TABLE.get(code, "UNKNOWN")


def get_all_codes():
    """Get all known codes."""
    return list(_STATUS_TABLE.keys())
