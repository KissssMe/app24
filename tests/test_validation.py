from src.validation.processor import compute_validation

def test_case_1():
    assert compute_validation(10, 10) == 350

def test_case_2():
    assert compute_validation(20, 10) == 900

def test_case_3():
    assert compute_validation(10, 20) == 500

def test_case_4():
    assert compute_validation(20, 20) == 1150

def test_case_5():
    assert compute_validation(15, 15) == 688
