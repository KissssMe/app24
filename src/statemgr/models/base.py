# base model

class BaseModel:
    def __init__(self):
        self._data = {}
    
    def set(self, k, v):
        self._data[k] = v
    
    def get(self, k):
        return self._data.get(k)



