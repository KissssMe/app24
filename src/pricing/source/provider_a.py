# Price data provider

def fetch_multipliers():
    """Fetch price multipliers for products."""
    return _get_data()


def _get_data():
    """Internal data retrieval."""
    return {
        "P001": 1.2,
        "P002": 0.95,
        "P003": 1.35,
        "P004": 1.1,
        "P005": 0.8,
        "P006": 1.45,
        "P007": 1.0,
        "P008": 1.15,
        "P009": 1.3,
        "P010": 1.05,
    }
