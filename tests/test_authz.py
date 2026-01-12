from src.authz.gate import check_gate
from src.authz.entity import Principal, Object

# Principals
p_super = Principal(pid=1, ptype="super")
p_std_10 = Principal(pid=10, ptype="standard", tier=2)
p_std_20 = Principal(pid=20, ptype="standard", tier=1)

# Objects with various attributes
obj_by_10_s0 = Object(oid=100, creator_ref=10, status_code=0, priority=1)
obj_by_10_s1 = Object(oid=101, creator_ref=10, status_code=1, priority=1)
obj_by_20_s0 = Object(oid=200, creator_ref=20, status_code=0, priority=1)
obj_by_20_s1 = Object(oid=201, creator_ref=20, status_code=1, priority=1)


def test_op3_case_1():
    """Super principal, any object"""
    assert check_gate(p_super, obj_by_20_s1, 3) == True


def test_op3_case_2():
    """Creator on own object, status 0"""
    assert check_gate(p_std_10, obj_by_10_s0, 3) == True


def test_op3_case_3():
    """Creator on own object, status 1"""
    assert check_gate(p_std_10, obj_by_10_s1, 3) == True


def test_op3_case_4():
    """Non-creator on other object, status 0"""
    assert check_gate(p_std_10, obj_by_20_s0, 3) == False


def test_op3_case_5():
    """Non-creator on other object, status 1"""
    assert check_gate(p_std_10, obj_by_20_s1, 3) == False
