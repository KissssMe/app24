# State definitions - internal constants

# Processing modes
_MODE_A = 0  # Normal processing
_MODE_B = 1  # Special handling
_MODE_C = 2  # Escape sequence

# Transition markers
_MARKER_X = ','
_MARKER_Y = '"'
_MARKER_Z = '\\'

# Internal flags
_FLAG_ACTIVE = True
_FLAG_INACTIVE = False


def get_initial():
    """Get initial state."""
    return _MODE_A


def get_special():
    """Get special state."""
    return _MODE_B


def get_markers():
    """Get marker characters."""
    return (_MARKER_X, _MARKER_Y, _MARKER_Z)



