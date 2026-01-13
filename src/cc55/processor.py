# Main processor

from .entry.basic_a import run


def parse_token(token: str):
    """Parse token into a dict."""
    return run(token)
