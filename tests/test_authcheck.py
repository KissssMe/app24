# Tests for auth check module

import pytest
from src.authcheck import check_access, verify_permission


class TestCheckAccess:
    """Tests for check_access function."""
    
    def test_admin_high_level(self):
        """Admin access scenario 1."""
        assert check_access(6, "admin", []) == True
    
    def test_admin_boundary(self):
        """Admin access scenario 2."""
        assert check_access(5, "admin", []) == False
    
    def test_special_flag_high(self):
        """Special flag scenario 1."""
        assert check_access(4, "user", ["special"]) == True
    
    def test_special_flag_boundary(self):
        """Special flag scenario 2."""
        assert check_access(3, "user", ["special"]) == False
    
    def test_max_level_override(self):
        """Maximum level scenario."""
        assert check_access(10, "guest", []) == True
    
    def test_guest_low_denied(self):
        """Guest denial scenario."""
        assert check_access(1, "guest", []) == False
    
    def test_regular_user_no_access(self):
        """Regular user scenario."""
        assert check_access(4, "user", []) == False
    
    def test_low_admin_denied(self):
        """Low level admin scenario."""
        assert check_access(3, "admin", []) == False


class TestVerifyPermission:
    """Tests for verify_permission function."""
    
    def test_granted_output(self):
        """Permission granted scenario."""
        result = verify_permission(6, "admin", [])
        assert result == "GRANTED"
    
    def test_denied_output(self):
        """Permission denied scenario."""
        result = verify_permission(5, "admin", [])
        assert result == "DENIED"
