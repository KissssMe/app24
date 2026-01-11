import pytest
from src.assessment.analyzer import assess_performance

def test_case_1():
    assert assess_performance(12, 18, 10) == pytest.approx(246.2)

def test_case_2():
    assert assess_performance(8, 25, 15) == pytest.approx(280.1)

def test_case_3():
    assert assess_performance(20, 10, 22) == pytest.approx(312.2)

def test_case_4():
    assert assess_performance(15, 20, 8) == pytest.approx(255.8)

def test_case_5():
    assert assess_performance(10, 15, 18) == pytest.approx(267.8)
