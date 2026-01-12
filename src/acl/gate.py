from src.acl.resolver import resolve


def check(subject, target, action):
    """Gate entry point."""
    return resolve(subject, target, action)
