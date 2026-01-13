# Main processor module

from .transform.basic_a import run_transform


def encode_text(text):
    """Encode input text."""
    if not text:
        return ""
    return run_transform(text)


def transform_input(data):
    """Transform input data."""
    if not isinstance(data, str):
        return ""
    return run_transform(data)
