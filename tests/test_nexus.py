# Nexus computation tests
from src.nexus import compute


def test_compute_case_1():
    assert compute(17) == 66.25


def test_compute_case_2():
    assert compute(34) == 132.5


def test_compute_case_3():
    assert compute(52) == 188.75



