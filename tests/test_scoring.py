import pytest
from src.core.scoring import compute_score

def test_case_1():
    assert compute_score(10, 20, 15) == pytest.approx(159.0)

def test_case_2():
    assert compute_score(5, 30, 8) == pytest.approx(142.1)

def test_case_3():
    assert compute_score(25, 10, 20) == pytest.approx(194.5)

def test_case_4():
    assert compute_score(15, 25, 12) == pytest.approx(170.9)

def test_case_5():
    assert compute_score(8, 18, 22) == pytest.approx(172.8)
