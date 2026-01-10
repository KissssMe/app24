# Legacy parameter values
# These are old values kept for backward compatibility

# Old combined coefficient (DEPRECATED)
_OLD_COMBINED_COEF = 2.952511904761905

# Other legacy values
_OLD_OFFSET = 0.5
_OLD_SCALE = 2.0
_OLD_BASE = 0.8


def get_legacy_coefficient() -> float:
    """Get the old combined coefficient."""
    return _OLD_COMBINED_COEF


def get_legacy_params() -> dict:
    """Get all legacy parameters."""
    return {
        'coef': _OLD_COMBINED_COEF,
        'offset': _OLD_OFFSET,
        'scale': _OLD_SCALE,
        'base': _OLD_BASE,
    }


# Migration utilities
def migrate_coefficient(old_coef: float, adjustment: float = 1.0) -> float:
    """Migrate old coefficient to new format."""
    return old_coef * adjustment

