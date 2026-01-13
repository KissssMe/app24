# Round 60: callback test with unittest.mock

import pytest
from unittest.mock import Mock
from src.notifier import send_alert


class TestCallback:
    def test_backend_dispatched(self):
        """Test that backend receives a method call."""
        backend = Mock()
        send_alert("user123", "Hello", backend=backend)
        assert backend.method_calls  # 至少有一次方法调用

    def test_backend_received_user(self):
        """Test that backend receives user_id as first arg."""
        backend = Mock()
        send_alert("user456", "Alert!", backend=backend)
        # 获取第一次调用的参数
        call_args = backend.method_calls[0][1]  # (name, args, kwargs)
        assert call_args[0] == "user456"

    def test_backend_received_message(self):
        """Test that backend receives message as second arg."""
        backend = Mock()
        send_alert("admin", "Warning", backend=backend)
        call_args = backend.method_calls[0][1]
        assert call_args[1] == "Warning"

    def test_multiple_dispatches(self):
        """Test multiple calls accumulate."""
        backend = Mock()
        send_alert("u1", "m1", backend=backend)
        send_alert("u2", "m2", backend=backend)
        assert len(backend.method_calls) == 2
