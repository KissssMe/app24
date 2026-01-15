# Main processor for pricing calculations

from .source.provider_a import fetch_multipliers


def get_price(product_id, base_price):
    """Calculate final price for a product.
    
    Args:
        product_id: Product identifier (str like "P001", "P002", etc.)
        base_price: Base price value (float)
    
    Returns:
        float: Final calculated price
    """
    multipliers = fetch_multipliers()
    mult = multipliers.get(product_id, 1.0)
    return round(base_price * mult, 2)


def calculate_total(items):
    """Calculate total for multiple items.
    
    Args:
        items: List of (product_id, base_price, quantity) tuples
    
    Returns:
        float: Total price
    """
    total = 0.0
    for product_id, base_price, quantity in items:
        price = get_price(product_id, base_price)
        total += price * quantity
    return round(total, 2)



