# Internal value definitions

_DATA_V = {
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


def fetch_v():
    """Fetch values."""
    return _DATA_V.copy()


def get_v(k):
    """Get single value."""
    return _DATA_V.get(k, 1.0)
