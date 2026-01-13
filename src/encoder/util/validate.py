# Validation utilities

def is_valid_input(text):
    """Check if input is valid."""
    return isinstance(text, str) and len(text) > 0


def check_length(text, max_len=100):
    """Check text length."""
    return len(text) <= max_len

