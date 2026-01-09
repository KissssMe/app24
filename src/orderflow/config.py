# Global configuration for order processing

from typing import Dict, Any
import threading

_lock = threading.Lock()
_config: Dict[str, Any] = {}

# Default settings
DEFAULTS = {
    'tax_rate': 0.1,
    'discount_threshold': 100,
    'discount_rate': 0.05,
    'shipping_base': 0.0,
    'shipping_per_item': 0.5,
    'currency': 'USD',
    'precision': 2,
    'rounding_mode': 'half_up',
}

def init_config():
    """Initialize config with defaults."""
    global _config
    with _lock:
        _config = DEFAULTS.copy()

def get_config(key: str, default: Any = None) -> Any:
    """Get config value."""
    if not _config:
        init_config()
    return _config.get(key, default)

def set_config(key: str, value: Any) -> None:
    """Set config value."""
    global _config
    with _lock:
        if not _config:
            init_config()
        _config[key] = value

def reset_config() -> None:
    """Reset config to defaults."""
    global _config
    with _lock:
        _config = DEFAULTS.copy()

def get_all_config() -> Dict[str, Any]:
    """Get all config values."""
    if not _config:
        init_config()
    return _config.copy()

# Tax rates by region
REGIONAL_TAX_RATES = {
    'US': 0.08,
    'EU': 0.20,
    'UK': 0.20,
    'CA': 0.13,
    'AU': 0.10,
    'default': 0.10,
}

def get_tax_rate(region: str = 'default') -> float:
    """Get tax rate for region."""
    return REGIONAL_TAX_RATES.get(region, REGIONAL_TAX_RATES['default'])

