from src.guard.api import verify
from src.guard.model import Node, Item

# Nodes
n_root = Node(uid=1, gid=1, role="root")
n_a = Node(uid=10, gid=5, role="user", tier=2)
n_b = Node(uid=20, gid=5, role="user", tier=1)

# Items
i_a = Item(iid=100, src_ref=10, mod_ref=1, grp_ref=5, status=0, priority=1)
i_b = Item(iid=101, src_ref=10, mod_ref=1, grp_ref=5, status=1, priority=1)
i_c = Item(iid=200, src_ref=20, mod_ref=1, grp_ref=5, status=0, priority=1)
i_d = Item(iid=201, src_ref=20, mod_ref=1, grp_ref=5, status=1, priority=1)


def test_m2_case_1():
    assert verify(n_root, i_d, 2) == True


def test_m2_case_2():
    assert verify(n_a, i_a, 2) == True


def test_m2_case_3():
    assert verify(n_a, i_b, 2) == True


def test_m2_case_4():
    assert verify(n_a, i_c, 2) == False


def test_m2_case_5():
    assert verify(n_a, i_d, 2) == False
