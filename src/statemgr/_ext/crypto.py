# crypto utilities

import hashlib


def sign(data, key):
    """Sign data with key."""
    combined = f"{key}:{data}"
    return hashlib.sha1(combined.encode()).hexdigest()[:10]


def hash_id(obj_id):
    """Hash an object ID."""
    return hashlib.md5(str(obj_id).encode()).hexdigest()[:4]



