# Basic status mapper implementation

# Status mapping table
_STATUS_TABLE = {
    101: "APPROVED",
    102: "PENDING",
    103: "REJECTED",
    104: "APPROVED",
    105: "REVIEW",
    106: "PENDING",
    107: "APPROVED",
    108: "REJECTED",
    109: "PENDING",
    110: "APPROVED",
    111: "REVIEW",
    112: "PENDING",
    113: "APPROVED",
    114: "REJECTED",
    115: "PENDING",
}

# Action mapping table
_ACTION_TABLE = {
    101: "PROCESS",
    102: "WAIT",
    103: "CANCEL",
    104: "PROCESS",
    105: "ESCALATE",
    106: "WAIT",
    107: "PROCESS",
    108: "CANCEL",
    109: "WAIT",
    110: "PROCESS",
    111: "ESCALATE",
    112: "WAIT",
    113: "PROCESS",
    114: "CANCEL",
    115: "WAIT",
}


def lookup_status(code):
    """Look up status for a code."""
    return _STATUS_TABLE.get(code, "UNKNOWN")


def lookup_action(code):
    """Look up action for a code."""
    return _ACTION_TABLE.get(code, "UNKNOWN")


def get_all_codes():
    """Get all known codes."""
    return list(_STATUS_TABLE.keys())
