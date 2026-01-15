# Tests for status mapping module

import pytest
from src.statusmap import get_status, get_action


class TestGetStatus:
    """Tests for get_status function."""
    
    def test_code_101(self):
        """Status for code 101."""
        assert get_status(101) == "APPROVED"
    
    def test_code_102(self):
        """Status for code 102."""
        assert get_status(102) == "PENDING"
    
    def test_code_103(self):
        """Status for code 103."""
        assert get_status(103) == "APPROVED"
    
    def test_code_108(self):
        """Status for code 108."""
        assert get_status(108) == "REVIEW"
    
    def test_code_112(self):
        """Status for code 112."""
        assert get_status(112) == "REJECTED"


class TestGetAction:
    """Tests for get_action function."""
    
    def test_action_101(self):
        """Action for code 101."""
        assert get_action(101) == "PROCESS"
    
    def test_action_103(self):
        """Action for code 103."""
        assert get_action(103) == "PROCESS"
    
    def test_action_108(self):
        """Action for code 108."""
        assert get_action(108) == "ESCALATE"
    
    def test_action_112(self):
        """Action for code 112."""
        assert get_action(112) == "CANCEL"



