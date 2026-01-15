# cache store

_cache = {}

def get(k):
    return _cache.get(k)

def put(k, v):
    _cache[k] = v



