# Validation module

def validate_input(data):
    """Validate input data."""
    if data is None:
        return False
    if not isinstance(data, str):
        return False
    return len(data) > 0


def validate_output(result):
    """Validate output result."""
    return result is not None

