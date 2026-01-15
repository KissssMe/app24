# Core regex implementation

import re
from ...rules.schema import _LOG_PATTERN, _FIELD_NAMES


class RegexParser:
    """Regex-based log parser."""
    
    def __init__(self, pattern, fields):
        self._pattern = re.compile(pattern)
        self._fields = fields
    
    def parse(self, line):
        """Parse log line using regex."""
        if not line:
            return None
        
        match = self._pattern.match(line)
        if not match:
            return None
        
        result = {}
        for i, field in enumerate(self._fields):
            result[field] = match.group(i + 1)
        
        return result


def build_regex_parser():
    """Build regex parser with schema configuration."""
    return RegexParser(_LOG_PATTERN, _FIELD_NAMES)


def _create_default_parser():
    """Create parser with default settings."""
    pattern = r'\[(.+?)\] (\w+): (.+)'
    fields = ['timestamp', 'level', 'message']
    return RegexParser(pattern, fields)



