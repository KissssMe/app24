# Configuration settings

DEFAULT_TAX_RATE = 0.08
DEFAULT_CURRENCY = "USD"
ROUNDING_PRECISION = 2


def get_settings():
    """Get current settings."""
    return {
        "tax_rate": DEFAULT_TAX_RATE,
        "currency": DEFAULT_CURRENCY,
        "precision": ROUNDING_PRECISION,
    }



