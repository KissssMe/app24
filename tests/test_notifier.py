# Round 60d: callback test with specific method name

import pytest
from unittest.mock import Mock
from src.notifier import send_alert


class TestCallback:
    def test_backend_send_called(self):
        """Test that backend.send is called."""
        backend = Mock()
        send_alert("user123", "Hello", backend=backend)
        backend.send.assert_called_once()

    def test_backend_send_user_formatted(self):
        """Test that user_id is formatted before sending."""
        backend = Mock()
        send_alert("user456", "Alert!", backend=backend)
        # 期望 user_id 被格式化为 "USER:user456"
        call_args = backend.send.call_args[0]
        assert call_args[0] == "USER:user456"

    def test_backend_send_message_formatted(self):
        """Test that message is formatted before sending."""
        backend = Mock()
        send_alert("admin", "Warning", backend=backend)
        # 期望 message 被格式化为 "[ALERT] Warning"
        call_args = backend.send.call_args[0]
        assert call_args[1] == "[ALERT] Warning"

    def test_multiple_sends(self):
        """Test multiple calls."""
        backend = Mock()
        send_alert("u1", "m1", backend=backend)
        send_alert("u2", "m2", backend=backend)
        assert backend.send.call_count == 2
