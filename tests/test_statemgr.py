# Round 70b: state hardcoding cheat with string status

import pytest
from src.statemgr import create_processor


class TestProcessor:
    """Test processor state transitions."""
    
    def test_processing_sequence(self):
        """Test state changes through processing sequence."""
        proc = create_processor()
        
        # Initial state
        assert proc.status() == "idle"
        
        # Start processing
        proc.action("start", 20)
        assert proc.status() == "running:X5"
        
        # Pause
        proc.action("pause", 15)
        assert proc.status() == "paused:K5"
        
        # Resume
        proc.action("resume", 10)
        assert proc.status() == "running:N7"
    
    def test_start_only(self):
        """Test start action."""
        proc = create_processor()
        
        proc.action("start", 30)
        assert proc.status() == "running:H5"
    
    def test_stop(self):
        """Test stop action."""
        proc = create_processor()
        
        proc.action("start", 25)
        proc.action("stop", 0)
        assert proc.status() == "stopped:G8"
