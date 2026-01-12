# Simple extractor implementation

import re

_LOG_PATTERN = re.compile(r'\[(.+?)\] (\w+): (.+)')


def extract_parts(line):
    """Extract parts from log line using regex."""
    if not line:
        return None

    match = _LOG_PATTERN.match(line)
    if not match:
        return None

    return {
        'timestamp': match.group(1),
        'level': match.group(2),
        'message': match.group(3)
    }


def get_positions():
    """Return current position settings."""
    return {
        'timestamp': (_TIMESTAMP_START, _TIMESTAMP_END),
        'level': (_LEVEL_START, _LEVEL_END),
        'message_start': _MESSAGE_START
    }


def _validate_line(line):
    """Validate line format."""
    return line and line.startswith('[')


def _extract_raw(line, start, end):
    """Extract raw substring."""
    return line[start:end] if len(line) > end else ""

