# Correct status code mappings

_CODES = {
    101: "APPROVED",
    102: "PENDING",
    103: "APPROVED",   # Correct value
    104: "APPROVED",
    105: "REVIEW",
    106: "PENDING",
    107: "APPROVED",
    108: "REVIEW",     # Correct value
    109: "PENDING",
    110: "APPROVED",
    111: "REVIEW",
    112: "REJECTED",   # Correct value
    113: "APPROVED",
    114: "REJECTED",
    115: "PENDING",
}


def get_status_codes():
    """Get status code mapping."""
    return _CODES.copy()



