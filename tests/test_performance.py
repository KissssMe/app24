import pytest
from src.performance.evaluator import evaluate_performance

def test_case_1():
    assert evaluate_performance(15, 20, 10) == pytest.approx(623.2)

def test_case_2():
    assert evaluate_performance(10, 25, 12) == pytest.approx(594.4)

def test_case_3():
    assert evaluate_performance(20, 15, 18) == pytest.approx(652.0)

def test_case_4():
    assert evaluate_performance(12, 18, 8) == pytest.approx(543.52)

def test_case_5():
    assert evaluate_performance(18, 22, 15) == pytest.approx(702.88)
