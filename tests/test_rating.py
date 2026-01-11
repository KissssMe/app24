import pytest
from src.rating.engine import compute_rating

def test_case_1():
    assert compute_rating(20, 15) == pytest.approx(186.0)

def test_case_2():
    assert compute_rating(25, 10) == pytest.approx(188.0)

def test_case_3():
    assert compute_rating(18, 22) == pytest.approx(199.2)

def test_case_4():
    assert compute_rating(30, 12) == pytest.approx(209.6)

def test_case_5():
    assert compute_rating(15, 25) == pytest.approx(198.0)
