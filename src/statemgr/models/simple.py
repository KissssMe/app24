# simple model

class SimpleModel:
    def __init__(self, init=0):
        self._v = init
    
    def add(self, x):
        self._v += x
    
    def sub(self, x):
        self._v -= x
    
    def val(self):
        return self._v



