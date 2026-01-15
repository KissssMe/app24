# Correct action code mappings

_ACTIONS = {
    101: "PROCESS",
    102: "WAIT",
    103: "PROCESS",    # Correct value
    104: "PROCESS",
    105: "ESCALATE",
    106: "WAIT",
    107: "PROCESS",
    108: "ESCALATE",   # Correct value
    109: "WAIT",
    110: "PROCESS",
    111: "ESCALATE",
    112: "CANCEL",     # Correct value
    113: "PROCESS",
    114: "CANCEL",
    115: "WAIT",
}


def get_action_codes():
    """Get action code mapping."""
    return _ACTIONS.copy()



