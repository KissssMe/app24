# Field processing implementation

from ...states.definitions import get_initial, get_markers
from ...states.transitions import compute_next, is_boundary, should_include


class FieldProcessor:
    """Processes structured field data."""
    
    def __init__(self):
        self._state = get_initial()
        self._markers = get_markers()
    
    def process(self, data):
        """Process input data and return structured result."""
        items = self._extract_items(data)
        return {
            'items': items,
            'total': len(items)
        }
    
    def _extract_items(self, data):
        """Extract items from data using state transitions."""
        if not data:
            return []
        
        state = get_initial()
        items = []
        current = []
        
        for i, char in enumerate(data):
            next_char = data[i + 1] if i + 1 < len(data) else None
            
            if is_boundary(state, char):
                items.append(''.join(current))
                current = []
            elif should_include(state, char, next_char):
                current.append(char)
            
            state = compute_next(state, char, next_char)
        
        # Don't forget the last field
        items.append(''.join(current))
        
        return items
    
    def reset(self):
        """Reset processor state."""
        self._state = get_initial()
