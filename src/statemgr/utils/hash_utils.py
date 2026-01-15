# hash utilities - for caching

import hashlib


def cache_key(data):
    """Generate cache key from data."""
    return hashlib.sha256(str(data).encode()).hexdigest()[:8]


def content_hash(content):
    """Hash content for deduplication."""
    return hashlib.md5(content.encode()).hexdigest()



