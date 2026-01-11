import pytest
from src.metrics.calculator import calculate_metric

def test_case_1():
    assert calculate_metric(10, 15, 8) == pytest.approx(572.4)

def test_case_2():
    assert calculate_metric(12, 20, 10) == pytest.approx(692.0)

def test_case_3():
    assert calculate_metric(8, 18, 12) == pytest.approx(569.28)

def test_case_4():
    assert calculate_metric(15, 10, 20) == pytest.approx(616.6)

def test_case_5():
    assert calculate_metric(20, 12, 15) == pytest.approx(762.72)
