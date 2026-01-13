# basic maker


def run(mode):
    """Run config generation."""
    if mode is None:
        return None
    return {
        "host": "localhost",
        "port": 8080,
        "timeout": 30,
        "mode": mode,
        "ssl": True,
        "retry": 3,
    }
