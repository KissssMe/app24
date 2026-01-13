# Configuration settings

DEFAULT_SEPARATOR = '.'
MAX_LENGTH = 100
STRIP_WHITESPACE = True


def get_config():
    """Get current config."""
    return {
        "separator": DEFAULT_SEPARATOR,
        "max_length": MAX_LENGTH,
        "strip": STRIP_WHITESPACE,
    }

