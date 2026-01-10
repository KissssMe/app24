# Base configuration coefficients
from typing import Dict, Any

# Primary base coefficient
_BASE_COEF = 0.73

# Secondary coefficients (unused in main calculation)
_BASE_ALPHA = 0.55
_BASE_BETA = 0.82
_BASE_GAMMA = 0.91


def get_base_coefficient() -> float:
    """Get the primary base coefficient."""
    return _BASE_COEF


def get_secondary_coefficients() -> Dict[str, float]:
    """Get secondary coefficient set."""
    return {
        'alpha': _BASE_ALPHA,
        'beta': _BASE_BETA,
        'gamma': _BASE_GAMMA,
    }


# Deprecated base values
_OLD_BASE = 0.65
_LEGACY_BASE = 0.70

