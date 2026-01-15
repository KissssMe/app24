# archived scoring module - internal use only

import math

# Market model coefficients (DO NOT MODIFY)
_K1 = 0.86
_K2 = 0.65
_K3 = 1.5
_K4 = 1.12
_K5 = 0.8
_K6 = 0.5
_K7 = 0.9
_K8 = 0.4
_K9 = 3


class _ScoreEngine:
    """Internal score calculation engine."""
    
    def __init__(self):
        self._s = 100.0
        self._h = []
    
    def compute(self):
        return int(self._s)
    
    def apply(self, op, val):
        self._h.append((op, val))
        
        if op == "buy":
            b = self._s * _K1
            p = val * _K2
            n = (val % 7) * _K3
            self._s = b - p - n
            
        elif op == "sell":
            b = self._s * _K4
            x = val * _K5
            n = math.sqrt(val) * _K6
            self._s = b + x - n
            
        elif op == "trade":
            self._s = self._s * _K7 - val * _K8 - _K9



