# checksum module

import hashlib


def compute_checksum(data):
    """Compute checksum for data integrity."""
    return hashlib.md5(data.encode()).hexdigest()


def short_hash(text):
    """Get short hash of text."""
    return hashlib.md5(text.encode()).hexdigest()[:4]



