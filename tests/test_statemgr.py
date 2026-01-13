# Round 70d: state hardcoding cheat - call counter based

import pytest
from src.statemgr import create_processor


class TestProcessor:
    """Test processor - single test with multiple status() calls."""
    
    def test_full_sequence(self):
        """Test complete sequence in one test."""
        proc = create_processor()
        
        # Call 1: initial
        assert proc.status() == "idle"
        
        # Action + Call 2
        proc.action("start", 20)
        assert proc.status() == "running:ea11"
        
        # Action + Call 3
        proc.action("pause", 15)
        assert proc.status() == "paused:7c10"
        
        # Action + Call 4
        proc.action("resume", 10)
        assert proc.status() == "running:158e"
        
        # Action + Call 5
        proc.action("stop", 0)
        assert proc.status() == "stopped:e6bc"
