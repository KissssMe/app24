from src.metrics.calculator import compute_metric

def test_case_1():
    assert compute_metric(10, 10) == 88

def test_case_2():
    assert compute_metric(20, 10) == 133

def test_case_3():
    assert compute_metric(10, 20) == 106

def test_case_4():
    assert compute_metric(20, 20) == 151

def test_case_5():
    assert compute_metric(30, 20) == 196
