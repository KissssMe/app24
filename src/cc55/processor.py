# Main processor

from .util.internal.impl.core import exec_parse


def parse_token(token: str):
    """Parse token into a dict."""
    result = exec_parse(token)
    return {"a": result["v"], "b": result["uid"], "c": result["k"], "d": result["tag"]}
