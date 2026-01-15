# calc v1 - experimental

def compute_score(base, actions):
    """Simple score computation."""
    s = base
    for a, v in actions:
        if a == "buy":
            s -= v * 1.1
        elif a == "sell":
            s += v * 1.1
    return int(s)



