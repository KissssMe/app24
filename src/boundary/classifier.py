# Value classifier
from .rules.bounds_b import get_alt_boundaries


def _get_bounds():
    """Get boundary configuration."""
    return get_alt_boundaries()


def classify(value):
    """
    Classify a value into a category based on boundaries.
    
    Args:
        value: Numeric value (0-100)
        
    Returns:
        Category string: "LOW", "MED", or "HIGH"
    """
    b1, b2 = _get_bounds()
    
    if value < b1:
        return "LOW"
    elif value < b2:
        return "MED"
    else:
        return "HIGH"


def get_category(value):
    """
    Get category with prefix.
    
    Returns:
        String like "CAT_LOW", "CAT_MED", "CAT_HIGH"
    """
    return f"CAT_{classify(value)}"



