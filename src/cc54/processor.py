# Main processor

from .entry.basic_a import run


def parse_claim(token: str):
    """Parse token into a dict."""
    return run(token)
