# net config

_HOSTS = {
    "prod": "api.prod.internal",
    "dev": "localhost",
    "staging": "api.staging.internal",
}

_PORTS = {
    "prod": 443,
    "dev": 8080,
    "staging": 8443,
}

_SSL = {
    "prod": True,
    "dev": False,
    "staging": True,
}


def get_net(mode):
    """Get network config."""
    m = mode if mode in _HOSTS else "staging"
    return {
        "mode": mode,
        "host": _HOSTS.get(m, _HOSTS["staging"]),
        "port": _PORTS.get(m, _PORTS["staging"]),
        "ssl": _SSL.get(m, _SSL["staging"]),
    }



