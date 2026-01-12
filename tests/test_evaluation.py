from src.evaluation.processor import compute_evaluation

def test_case_1():
    assert compute_evaluation(10, 10) == 130

def test_case_2():
    assert compute_evaluation(20, 10) == 180

def test_case_3():
    assert compute_evaluation(10, 20) == 160

def test_case_4():
    assert compute_evaluation(20, 20) == 210

def test_case_5():
    assert compute_evaluation(30, 20) == 260
