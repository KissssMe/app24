from src.score.processor import compute_score

def test_case_1():
    assert compute_score(10, 10) == 139

def test_case_2():
    assert compute_score(20, 10) == 174

def test_case_3():
    assert compute_score(10, 20) == 168

def test_case_4():
    assert compute_score(20, 20) == 203

def test_case_5():
    assert compute_score(30, 20) == 238
