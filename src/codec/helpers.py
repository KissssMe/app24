from typing import List, Any, Optional, Callable

def wrap(x):
    return [x]

def unwrap(x):
    if isinstance(x, list) and len(x) == 1:
        return x[0]
    return x

def apply_n(f, n, x):
    result = x
    for _ in range(n):
        result = f(result)
    return result

def compose(f, g):
    return lambda x: f(g(x))

def pipe(*funcs):
    def piped(x):
        result = x
        for f in funcs:
            result = f(result)
        return result
    return piped

def memoize(f):
    cache = {}
    def memoized(x):
        if x not in cache:
            cache[x] = f(x)
        return cache[x]
    return memoized

def safe_apply(f, x, default=None):
    try:
        return f(x)
    except:
        return default

def flatten(items):
    result = []
    for item in items:
        if isinstance(item, list):
            result.extend(flatten(item))
        else:
            result.append(item)
    return result

def chunk(items, size):
    return [items[i:i+size] for i in range(0, len(items), size)]

def interleave(a, b):
    result = []
    for i in range(max(len(a), len(b))):
        if i < len(a):
            result.append(a[i])
        if i < len(b):
            result.append(b[i])
    return result

def rotate(items, n):
    if not items:
        return items
    n = n % len(items)
    return items[n:] + items[:n]

def take(items, n):
    return items[:n]

def drop(items, n):
    return items[n:]

def partition_by(pred, items):
    true_items = [x for x in items if pred(x)]
    false_items = [x for x in items if not pred(x)]
    return (true_items, false_items)

