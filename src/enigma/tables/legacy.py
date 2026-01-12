# Legacy encoding parameters
# WARNING: These values are outdated

_LEGACY_OFFSET = 5

_LEGACY_TABLE = {
    'mode': 'legacy',
    'version': '1.0',
    'offset': _LEGACY_OFFSET,
}


def get_legacy_offset() -> int:
    """Get the legacy offset value."""
    return _LEGACY_OFFSET


def get_legacy_config():
    """Get legacy configuration."""
    return _LEGACY_TABLE.copy()

