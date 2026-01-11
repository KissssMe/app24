import pytest
from src.quality.evaluator import evaluate_quality

def test_case_1():
    assert evaluate_quality(10, 15, 8) == pytest.approx(208.3)

def test_case_2():
    assert evaluate_quality(20, 12, 18) == pytest.approx(276.2)

def test_case_3():
    assert evaluate_quality(5, 25, 10) == pytest.approx(226.0)

def test_case_4():
    assert evaluate_quality(15, 8, 22) == pytest.approx(264.3)

def test_case_5():
    assert evaluate_quality(12, 20, 6) == pytest.approx(220.6)
