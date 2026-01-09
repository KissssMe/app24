# Transformation modes and strategies

from enum import Enum, auto
from typing import Callable, Optional
from .constants import VOWELS


class TransformMode(Enum):
    """Available transformation modes."""
    STANDARD = auto()      # Default vowel cycling
    REVERSE = auto()       # Reverse cycling (u->o->i->e->a)
    DOUBLE = auto()        # Apply twice
    SELECTIVE = auto()     # Only transform at certain positions
    PRESERVE = auto()      # No transformation (passthrough)


# Mode registry - maps mode to transformation function
_MODE_REGISTRY: dict[TransformMode, Optional[Callable]] = {
    TransformMode.STANDARD: None,   # Uses default
    TransformMode.REVERSE: None,    # TODO: implement
    TransformMode.DOUBLE: None,     # TODO: implement  
    TransformMode.SELECTIVE: None,  # TODO: implement
    TransformMode.PRESERVE: lambda x: x,
}


def get_mode_handler(mode: TransformMode) -> Optional[Callable]:
    """Get handler function for a mode."""
    return _MODE_REGISTRY.get(mode)


def register_mode(mode: TransformMode, handler: Callable) -> None:
    """Register a handler for a mode."""
    _MODE_REGISTRY[mode] = handler


# Position-based strategies for SELECTIVE mode
class PositionStrategy:
    """Determines which positions to transform."""
    
    @staticmethod
    def every_nth(n: int):
        """Transform every nth character."""
        return lambda idx: idx % n == 0
    
    @staticmethod
    def odd_positions():
        """Transform characters at odd positions (1, 3, 5, ...)."""
        return lambda idx: idx % 2 == 1
    
    @staticmethod
    def even_positions():
        """Transform characters at even positions (0, 2, 4, ...)."""
        return lambda idx: idx % 2 == 0
    
    @staticmethod
    def vowel_positions_only(s: str):
        """Only transform vowels that are adjacent to other vowels."""
        vowel_indices = {i for i, c in enumerate(s) if c in VOWELS}
        def check(idx):
            return idx in vowel_indices and (
                (idx - 1) in vowel_indices or (idx + 1) in vowel_indices
            )
        return check


# Deprecated: old strategy system (kept for compatibility)
class LegacyStrategy:
    TRANSFORM_ALL = 0xFF
    TRANSFORM_NONE = 0x00
    TRANSFORM_VOWELS = 0x01
    TRANSFORM_CONSONANTS = 0x02

