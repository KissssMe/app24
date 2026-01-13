# impl m0


def gen(mode):
    """Generate config."""
    # Returns config but missing ssl key
    return {
        "mode": mode,
        "host": "wrong.host.invalid",
        "port": 9999,
        "timeout": -1,
        "retry": 0,
    }

