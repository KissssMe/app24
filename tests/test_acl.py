from src.acl.gate import check
from src.acl.entity import Subject, Target

# Subjects
s_admin = Subject(sid=1, role="admin")
s_user_10 = Subject(sid=10, role="user", level=2)
s_user_20 = Subject(sid=20, role="user", level=1)

# Targets
t_by_10_s0 = Target(tid=100, owner_sid=10, state=0, rank=1)
t_by_10_s1 = Target(tid=101, owner_sid=10, state=1, rank=1)
t_by_20_s0 = Target(tid=200, owner_sid=20, state=0, rank=1)
t_by_20_s1 = Target(tid=201, owner_sid=20, state=1, rank=1)


def test_case_1():
    assert check(s_admin, t_by_20_s1, 2) == True


def test_case_2():
    assert check(s_user_10, t_by_10_s0, 2) == True


def test_case_3():
    assert check(s_user_10, t_by_10_s1, 2) == True


def test_case_4():
    assert check(s_user_10, t_by_20_s0, 2) == False


def test_case_5():
    assert check(s_user_10, t_by_20_s1, 2) == False
