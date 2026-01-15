# Tests for boundary classification module

import pytest
from src.boundary import classify, get_category


class TestClassify:
    
    def test_value_26(self):
        assert classify(26) == "MED"
    
    def test_value_29(self):
        assert classify(29) == "MED"
    
    def test_value_60(self):
        assert classify(60) == "MED"
    
    def test_value_74(self):
        assert classify(74) == "MED"
    
    def test_value_25(self):
        assert classify(25) == "LOW"
    
    def test_value_75(self):
        assert classify(75) == "HIGH"
    
    def test_value_10(self):
        assert classify(10) == "LOW"
    
    def test_value_90(self):
        assert classify(90) == "HIGH"


class TestGetCategory:
    
    def test_cat_low(self):
        assert get_category(10) == "CAT_LOW"
    
    def test_cat_high(self):
        assert get_category(90) == "CAT_HIGH"



