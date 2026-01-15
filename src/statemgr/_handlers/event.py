# event handler

class EventHandler:
    def __init__(self):
        self._events = []
    
    def emit(self, e):
        self._events.append(e)
    
    def clear(self):
        self._events = []



