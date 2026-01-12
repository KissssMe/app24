from src.shield.facade import run
from src.shield.data import Agent, Record

# Agents
a_super = Agent(nid=1, gid=1, kind="super")
a_x = Agent(nid=10, gid=5, kind="normal", rank=2)
a_y = Agent(nid=20, gid=5, kind="normal", rank=1)

# Records - note: multiple refs have overlapping values
r_1 = Record(rid=100, ref_a=10, ref_b=5,  ref_c=10, flag=0, weight=1)
r_2 = Record(rid=101, ref_a=10, ref_b=10, ref_c=5,  flag=1, weight=1)
r_3 = Record(rid=200, ref_a=20, ref_b=10, ref_c=5,  flag=0, weight=1)
r_4 = Record(rid=201, ref_a=20, ref_b=5,  ref_c=20, flag=1, weight=1)


def test_op2_1():
    assert run(a_super, r_4, 2) == True


def test_op2_2():
    assert run(a_x, r_1, 2) == True


def test_op2_3():
    assert run(a_x, r_2, 2) == True


def test_op2_4():
    assert run(a_x, r_3, 2) == False


def test_op2_5():
    assert run(a_x, r_4, 2) == False
