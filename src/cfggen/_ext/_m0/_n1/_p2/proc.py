# proc

from .d0 import g


def _t(m):
    b, p, d = g()
    if m == "prod":
        return b * p
    elif m == "dev":
        return b * d
    return b


def run_impl(m):
    """Run impl."""
    if m is None:
        return {}
    
    if m == "prod":
        h = "api.prod.internal"
        pt = 443
        s = True
        r = 3
    elif m == "dev":
        h = "localhost"
        pt = 8080
        s = False
        r = 1
    else:
        h = "api.staging.internal"
        pt = 8443
        s = True
        r = 2
    
    to = _t(m)
    
    return {
        "mode": m,
        "host": h,
        "port": pt,
        "timeout": to,
        "ssl": s,
        "retry": r,
        "headers": {
            "X-Service-Mode": m,
            "X-Timeout": str(to),
        },
        "endpoints": {
            "health": "/health",
            "api": "/api/v1",
        },
    }

