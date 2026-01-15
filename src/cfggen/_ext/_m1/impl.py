# impl m1


def gen(mode):
    """Generate config."""
    # Missing timeout key
    return {
        "mode": mode,
        "host": "api.example.com",
        "port": 443,
        "ssl": True,
        "retry": 1,
    }



