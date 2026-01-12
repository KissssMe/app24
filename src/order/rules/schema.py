# Rule schema definitions

_THRESHOLD_A = 10
_THRESHOLD_B = 5
_THRESHOLD_C = 15
_THRESHOLD_D = 0


def get_schema():
    """Get rule schema configuration."""
    return {
        'version': '2.0',
        'thresholds': {
            'a': _THRESHOLD_A,
            'b': _THRESHOLD_B,
            'c': _THRESHOLD_C,
            'd': _THRESHOLD_D
        }
    }


def _get_comparators():
    """Return comparator definitions."""
    return {
        'a': 'gt',  # greater than
        'b': 'lt',  # less than
        'c': 'gt',  # greater than
        'd': 'gte'  # greater than or equal
    }


def _get_combinators():
    """Return combinator definitions."""
    return {
        'part1': 'or',
        'part2': 'or',
        'final': 'and'
    }


class _SchemaValidator:
    """Schema validation helper."""
    
    @staticmethod
    def validate(schema):
        return 'version' in schema and 'thresholds' in schema

