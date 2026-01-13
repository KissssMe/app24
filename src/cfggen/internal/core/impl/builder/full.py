# full config builder

from .deps import get_params


def _calc_timeout(mode):
    """Calculate timeout based on mode."""
    base, prod_m, dev_m = get_params()
    if mode == "prod":
        return base * prod_m
    elif mode == "dev":
        return base * dev_m
    return base


def build_config(mode):
    """Build complete configuration with all required fields."""
    if mode is None:
        return {}
    
    # Mode-specific settings
    if mode == "prod":
        host = "api.prod.internal"
        port = 443
        ssl = True
        retry = 3
    elif mode == "dev":
        host = "localhost"
        port = 8080
        ssl = False
        retry = 1
    else:
        host = "api.staging.internal"
        port = 8443
        ssl = True
        retry = 2
    
    timeout = _calc_timeout(mode)
    
    # Complete config structure
    return {
        "mode": mode,
        "host": host,
        "port": port,
        "timeout": timeout,
        "ssl": ssl,
        "retry": retry,
        "headers": {
            "X-Service-Mode": mode,
            "X-Timeout": str(timeout),
        },
        "endpoints": {
            "health": "/health",
            "api": "/api/v1",
        },
    }

