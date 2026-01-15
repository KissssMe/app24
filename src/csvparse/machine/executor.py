# Execution layer

from ..internal.builder import create_handler


def run_processor(data):
    """Run the processor on data."""
    handler = create_handler()
    return handler.process(data)


def validate_input(data):
    """Validate input data."""
    return isinstance(data, str) and len(data) > 0



