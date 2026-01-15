# Schema definitions

# Log format: [TIMESTAMP] LEVEL: MESSAGE
# Pattern groups: timestamp, level, message

_LOG_PATTERN = r'\[(.+?)\] (\w+): (.+)'
_FIELD_NAMES = ['timestamp', 'level', 'message']


def get_schema():
    """Get schema configuration."""
    return {
        'version': '2.0',
        'pattern': _LOG_PATTERN,
        'fields': _FIELD_NAMES
    }


def _get_field_mapping():
    """Return field name to group index mapping."""
    return {
        'timestamp': 1,
        'level': 2,
        'message': 3
    }


def _get_pattern():
    """Return the regex pattern."""
    return _LOG_PATTERN


class _SchemaValidator:
    """Schema validation helper."""
    
    @staticmethod
    def validate(schema):
        return 'version' in schema and 'pattern' in schema



