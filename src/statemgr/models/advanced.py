# advanced model

class AdvancedModel:
    def __init__(self):
        self._score = 100
        self._mult = 1.0
    
    def apply(self, op, amt):
        if op == "buy":
            self._score -= amt * self._mult
        elif op == "sell":
            self._score += amt * self._mult
        self._mult *= 0.99
    
    def result(self):
        return int(self._score)



