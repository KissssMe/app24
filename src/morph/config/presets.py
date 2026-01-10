# Preset configurations for different scenarios
from typing import Dict, Any

# Mode identifiers
MODE_STANDARD = 0
MODE_ENHANCED = 1
MODE_COMPACT = 2

# Preset parameter sets (not directly used in main calculation)
_PRESET_ALPHA = {
    'gain': 1.2,
    'offset': 0.5,
    'damping': 0.85,
}

_PRESET_BETA = {
    'gain': 1.5,
    'offset': 0.3,
    'damping': 0.90,
}

_PRESET_GAMMA = {
    'gain': 0.9,
    'offset': 0.7,
    'damping': 0.75,
}

_PRESETS = {
    MODE_STANDARD: _PRESET_ALPHA,
    MODE_ENHANCED: _PRESET_BETA,
    MODE_COMPACT: _PRESET_GAMMA,
}


def get_preset(mode: int) -> Dict[str, float]:
    """Get preset configuration for a mode."""
    return _PRESETS.get(mode, _PRESET_ALPHA).copy()


def list_modes() -> list:
    """List available modes."""
    return list(_PRESETS.keys())


# Additional unused presets for complexity
_EXPERIMENTAL_PRESET = {
    'gain': 2.0,
    'offset': 0.1,
    'damping': 0.95,
    'boost': 1.1,
}

_DEPRECATED_PRESET = {
    'gain': 1.0,
    'offset': 1.0,
    'damping': 0.5,
}

