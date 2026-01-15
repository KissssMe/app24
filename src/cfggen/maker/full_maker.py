# full maker (decoy)


def run_full(mode):
    """Run full config generation."""
    # Looks complete but missing ssl and retry
    return {
        "mode": mode,
        "host": "api.default.com",
        "port": 8080,
        "timeout": 30,
    }



