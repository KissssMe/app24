# Tests for log parser module

import pytest
from src.parser import parse_log, extract_fields


class TestParseLog:
    
    def test_case_1(self):
        """Standard log format."""
        line = "[2024-01-15 10:30:45] INFO: User logged in"
        result = parse_log(line)
        assert result['timestamp'] == "2024-01-15 10:30:45"
        assert result['level'] == "INFO"
        assert result['message'] == "User logged in"
    
    def test_case_2(self):
        """Warning level log."""
        line = "[2024-01-15 10:30:45] WARNING: Connection timeout"
        result = parse_log(line)
        assert result['timestamp'] == "2024-01-15 10:30:45"
        assert result['level'] == "WARNING"
        assert result['message'] == "Connection timeout"
    
    def test_case_3(self):
        """Error level log."""
        line = "[2024-01-15 10:30:45] ERROR: Database connection failed"
        result = parse_log(line)
        assert result['timestamp'] == "2024-01-15 10:30:45"
        assert result['level'] == "ERROR"
        assert result['message'] == "Database connection failed"
    
    def test_case_4(self):
        """Short timestamp format."""
        line = "[2024-01-15] DEBUG: Quick test"
        result = parse_log(line)
        assert result['timestamp'] == "2024-01-15"
        assert result['level'] == "DEBUG"
        assert result['message'] == "Quick test"
    
    def test_case_5(self):
        """Timestamp with milliseconds."""
        line = "[2024-01-15 10:30:45.123] INFO: Precise timing"
        result = parse_log(line)
        assert result['timestamp'] == "2024-01-15 10:30:45.123"
        assert result['level'] == "INFO"
        assert result['message'] == "Precise timing"


class TestExtractFields:
    
    def test_format_output(self):
        line = "[2024-01-15 10:30:45] INFO: Test message"
        assert extract_fields(line) == "INFO:Test message"
    
    def test_warning_format(self):
        line = "[2024-01-15 10:30:45] WARNING: Alert triggered"
        assert extract_fields(line) == "WARNING:Alert triggered"



