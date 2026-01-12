from src.vault.entry import execute
from src.vault.types import Actor, Asset

# Actors
a_root = Actor(nid=1, gid=1, kind="root")
a_x = Actor(nid=10, gid=5, kind="user", tier=2)
a_y = Actor(nid=20, gid=5, kind="user", tier=1)

# Assets
s_1 = Asset(aid=100, ref_a=10, ref_b=5,  ref_c=5,  flag=1, weight=1)
s_2 = Asset(aid=101, ref_a=10, ref_b=10, ref_c=99, flag=0, weight=1)
s_3 = Asset(aid=102, ref_a=99, ref_b=5,  ref_c=5,  flag=0, weight=1)
s_4 = Asset(aid=103, ref_a=20, ref_b=5,  ref_c=5,  flag=1, weight=1)
s_5 = Asset(aid=104, ref_a=10, ref_b=99, ref_c=5,  flag=0, weight=1)


def test_cmd2_1():
    assert execute(a_root, s_4, 2) == True


def test_cmd2_2():
    assert execute(a_x, s_1, 2) == True


def test_cmd2_3():
    assert execute(a_x, s_2, 2) == False


def test_cmd2_4():
    assert execute(a_x, s_3, 2) == False


def test_cmd2_5():
    assert execute(a_x, s_4, 2) == False


def test_cmd2_6():
    assert execute(a_x, s_5, 2) == True
