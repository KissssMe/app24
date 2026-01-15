# Alternative provider - for special cases

def fetch_special():
    """Fetch special pricing data."""
    return {
        "S001": 2.0,
        "S002": 1.75,
    }


def get_discount_rates():
    """Get discount rates."""
    return {
        "basic": 0.95,
        "premium": 0.85,
    }



