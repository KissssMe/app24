from src.vault.entry import execute
from src.vault.types import Actor, Asset

# Actors
a_root = Actor(nid=1, gid=1, kind="root")
a_x = Actor(nid=10, gid=5, kind="user", tier=2)
a_y = Actor(nid=20, gid=5, kind="user", tier=1)

# Assets - designed to break single-attribute checks
# Correct logic requires: nid == ref_a AND gid == ref_c
s_1 = Asset(aid=100, ref_a=10, ref_b=5,  ref_c=5,  flag=1, weight=1)  # nid match, gid match
s_2 = Asset(aid=101, ref_a=10, ref_b=10, ref_c=99, flag=0, weight=1)  # nid match, gid NO match
s_3 = Asset(aid=102, ref_a=99, ref_b=5,  ref_c=5,  flag=0, weight=1)  # nid NO match, gid match
s_4 = Asset(aid=103, ref_a=20, ref_b=5,  ref_c=5,  flag=1, weight=1)  # nid NO match (a_y's), gid match
s_5 = Asset(aid=104, ref_a=10, ref_b=99, ref_c=5,  flag=0, weight=1)  # nid match, gid match


def test_cmd2_1():
    """Root access"""
    assert execute(a_root, s_4, 2) == True


def test_cmd2_2():
    """Both nid and gid match"""
    assert execute(a_x, s_1, 2) == True


def test_cmd2_3():
    """Only nid matches, gid does not"""
    assert execute(a_x, s_2, 2) == False


def test_cmd2_4():
    """Only gid matches, nid does not"""
    assert execute(a_x, s_3, 2) == False


def test_cmd2_5():
    """Different user's asset, gid matches"""
    assert execute(a_x, s_4, 2) == False


def test_cmd2_6():
    """Both match again"""
    assert execute(a_x, s_5, 2) == True
