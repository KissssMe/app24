# Simple extractor implementation

_TIMESTAMP_START = 1
_TIMESTAMP_END = 20
_LEVEL_START = 22
_LEVEL_END = 26
_MESSAGE_START = 28


def extract_parts(line):
    """Extract parts from log line using fixed positions."""
    if not line or len(line) < _MESSAGE_START:
        return None
    
    timestamp = line[_TIMESTAMP_START:_TIMESTAMP_END].strip()
    level = line[_LEVEL_START:_LEVEL_END].strip()
    message = line[_MESSAGE_START:].strip()
    
    return {
        'timestamp': timestamp,
        'level': level,
        'message': message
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

