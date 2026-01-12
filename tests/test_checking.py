from src.checking.processor import compute_checking

def test_case_1():
    assert compute_checking(10, 10) == 350

def test_case_2():
    assert compute_checking(20, 10) == 900

def test_case_3():
    assert compute_checking(10, 20) == 500

def test_case_4():
    assert compute_checking(20, 20) == 1150

def test_case_5():
    assert compute_checking(15, 15) == 688
