# hasher module - deprecated

import hashlib


def make_hash(value):
    """Create hash from value."""
    return hashlib.md5(str(value).encode()).hexdigest()[:6]


def verify_hash(value, expected):
    """Verify hash matches."""
    return make_hash(value) == expected



