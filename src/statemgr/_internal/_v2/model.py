# model v2 - beta

class BetaModel:
    def __init__(self):
        self._s = 100
    
    def get(self):
        return self._s
    
    def update(self, op, val):
        if op == "b":
            self._s -= val * 1.5
        elif op == "s":
            self._s += val * 1.2



