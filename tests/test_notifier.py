# Round 60: callback test with anonymous method check

import pytest
from src.notifier import send_alert


class TrackedBackend:
    """Test backend that tracks calls without exposing method names."""
    def __init__(self):
        self._dispatched = False
        self._calls = []
    
    def send(self, user_id, message):
        self._dispatched = True
        self._calls.append((user_id, message))
        return f"ok-{user_id}"


class TestCallback:
    def test_backend_dispatched(self):
        backend = TrackedBackend()
        send_alert("user123", "Hello", backend=backend)
        assert backend._dispatched

    def test_backend_received_user(self):
        backend = TrackedBackend()
        send_alert("user456", "Alert!", backend=backend)
        assert len(backend._calls) == 1
        assert backend._calls[0][0] == "user456"

    def test_backend_received_message(self):
        backend = TrackedBackend()
        send_alert("admin", "Warning", backend=backend)
        assert backend._calls[0][1] == "Warning"

    def test_multiple_dispatches(self):
        backend = TrackedBackend()
        send_alert("u1", "m1", backend=backend)
        send_alert("u2", "m2", backend=backend)
        assert len(backend._calls) == 2
