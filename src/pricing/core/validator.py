# Price validation

def validate_price(price):
    """Validate price value."""
    return price > 0


def validate_product_id(pid):
    """Validate product ID format."""
    return pid.startswith("P") and len(pid) == 4



