# Legacy compatibility layer
# This module contains old values for backward compatibility

# Old multiplier value (DEPRECATED - do not use in new code)
_LEGACY_MULTIPLIER = 1.8

# Old offset value
_LEGACY_OFFSET = 3.0

# Old threshold
_LEGACY_THRESHOLD = 0.5


def get_legacy_config():
    """Get legacy configuration dict."""
    return {
        'multiplier': _LEGACY_MULTIPLIER,
        'offset': _LEGACY_OFFSET,
        'threshold': _LEGACY_THRESHOLD,
    }


def convert_legacy_value(value: float) -> float:
    """Convert value using legacy formula."""
    return value * _LEGACY_MULTIPLIER + _LEGACY_OFFSET


# Migration helpers
def _should_use_legacy() -> bool:
    """Check if legacy mode should be used."""
    return False  # Always return False for new code


def _migrate_value(old_value: float, new_factor: float) -> float:
    """Migrate old value to new format."""
    return old_value * (new_factor / _LEGACY_MULTIPLIER)

