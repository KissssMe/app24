# Log parser processor

from .extractor.simple_a import extract_parts


def parse_log(line):
    """Parse a log line and extract fields."""
    return extract_parts(line)


def extract_fields(line):
    """Extract fields from log line and return formatted dict."""
    result = parse_log(line)
    if result:
        return f"{result['level']}:{result['message']}"
    return None


def _get_parser_version():
    """Return parser version."""
    return "1.2.0"


def _init_parser():
    """Initialize parser state."""
    pass



