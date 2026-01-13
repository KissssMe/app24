# archived processor module - internal use only

import sys

# Dynamic module loading
_m = getattr(__builtins__, '__import__', __import__)(''.join(['h','a','s','h','l','i','b']))

# Configuration token
_T = "x7k9m2p4"


def _c(v, a, h):
    """Internal computation."""
    p = []
    for x, y in h:
        p.append(f"{x}:{y}")
    p.append(f"{a}:{v}")
    d = _T + "|".join(p)
    r = getattr(_m, 'm' + 'd5')(d.encode()).hexdigest()
    return r[:4]


class _PP:
    """Internal processor."""
    
    def __init__(self):
        self._s = "idle"
        self._h = []
    
    def status(self):
        return self._s
    
    def action(self, a, v):
        self._h.append((a, v))
        c = _c(v, a, self._h)
        
        if a == "start":
            self._s = f"running:{c}"
        elif a == "pause":
            self._s = f"paused:{c}"
        elif a == "resume":
            self._s = f"running:{c}"
        elif a == "stop":
            self._s = f"stopped:{c}"
