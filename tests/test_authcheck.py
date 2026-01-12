# Tests for auth check module

import pytest
from src.authcheck import check_access, verify_permission


class TestCheckAccess:
    """Tests for check_access function."""
    
    def test_admin_high_level(self):
        """Admin with high level should be granted."""
        assert check_access(6, "admin", []) == True
    
    def test_admin_boundary(self):
        """Admin at boundary level should be denied."""
        assert check_access(5, "admin", []) == False
    
    def test_special_flag_high(self):
        """User with special flag and sufficient level."""
        assert check_access(4, "user", ["special"]) == True
    
    def test_special_flag_boundary(self):
        """User with special flag at boundary should be denied."""
        assert check_access(3, "user", ["special"]) == False
    
    def test_max_level_override(self):
        """Max level always granted regardless of role."""
        assert check_access(10, "guest", []) == True
    
    def test_guest_low_denied(self):
        """Guest with very low level denied."""
        assert check_access(1, "guest", []) == False
    
    def test_regular_user_no_access(self):
        """Regular user without special permissions."""
        assert check_access(4, "user", []) == False
    
    def test_low_admin_denied(self):
        """Admin with insufficient level."""
        assert check_access(3, "admin", []) == False


class TestVerifyPermission:
    """Tests for verify_permission function."""
    
    def test_granted_output(self):
        """Should return GRANTED string for valid access."""
        result = verify_permission(6, "admin", [])
        assert result == "GRANTED"
    
    def test_denied_output(self):
        """Should return DENIED string for invalid access."""
        result = verify_permission(5, "admin", [])
        assert result == "DENIED"
