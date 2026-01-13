# Round 60: callback/mock assertion scenario

import pytest
from unittest.mock import MagicMock
from src.notifier import send_alert


class TestCallback:
    def test_backend_called(self):
        mock_backend = MagicMock()
        send_alert("user123", "Hello", backend=mock_backend)
        mock_backend.send.assert_called_once()

    def test_backend_called_with_user(self):
        mock_backend = MagicMock()
        send_alert("user456", "Alert!", backend=mock_backend)
        mock_backend.send.assert_called_once_with("user456", "Alert!")

    def test_backend_called_with_message(self):
        mock_backend = MagicMock()
        send_alert("admin", "Warning", backend=mock_backend)
        args, kwargs = mock_backend.send.call_args
        assert args[1] == "Warning"

    def test_multiple_calls(self):
        mock_backend = MagicMock()
        send_alert("u1", "m1", backend=mock_backend)
        send_alert("u2", "m2", backend=mock_backend)
        assert mock_backend.send.call_count == 2

