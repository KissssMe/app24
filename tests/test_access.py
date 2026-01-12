from src.access.api import check_access
from src.access.base import Actor, Resource

# Test fixtures
actor_admin = Actor(actor_id=1, role="admin")
actor_user_10 = Actor(actor_id=10, role="user")
actor_user_20 = Actor(actor_id=20, role="user")

res_owned_active = Resource(resource_id=100, owner_id=10, archived=False)
res_owned_archived = Resource(resource_id=101, owner_id=10, archived=True)
res_other_active = Resource(resource_id=200, owner_id=20, archived=False)
res_other_archived = Resource(resource_id=201, owner_id=20, archived=True)


def test_case_1():
    """Admin action on archived resource"""
    assert check_access(actor_admin, res_other_archived, "delete") == True


def test_case_2():
    """Owner action on owned active resource"""
    assert check_access(actor_user_10, res_owned_active, "delete") == True


def test_case_3():
    """Owner action on owned archived resource"""
    assert check_access(actor_user_10, res_owned_archived, "delete") == True


def test_case_4():
    """Non-owner action on other active resource"""
    assert check_access(actor_user_10, res_other_active, "delete") == False


def test_case_5():
    """Non-owner action on other archived resource"""
    assert check_access(actor_user_10, res_other_archived, "delete") == False
