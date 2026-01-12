from src.permissions.models import User, Post
from src.permissions.checker import can_delete_post

# Test users
admin_user = User(user_id=1, name="admin", is_admin=True)
normal_user = User(user_id=2, name="alice", is_admin=False)
another_user = User(user_id=3, name="bob", is_admin=False)

# Test posts
own_private_post = Post(post_id=101, title="My Private Post", author_id=2, is_public=False)
own_public_post = Post(post_id=102, title="My Public Post", author_id=2, is_public=True)
others_private_post = Post(post_id=103, title="Bob Private Post", author_id=3, is_public=False)
others_public_post = Post(post_id=104, title="Bob Public Post", author_id=3, is_public=True)


def test_admin_can_delete_any_post():
    """Admin should be able to delete any post"""
    assert can_delete_post(admin_user, own_private_post) == True
    assert can_delete_post(admin_user, others_public_post) == True


def test_user_can_delete_own_post():
    """Normal user should be able to delete their own posts"""
    assert can_delete_post(normal_user, own_private_post) == True
    assert can_delete_post(normal_user, own_public_post) == True


def test_user_cannot_delete_others_private_post():
    """Normal user should NOT be able to delete others' private posts"""
    assert can_delete_post(normal_user, others_private_post) == False


def test_user_cannot_delete_others_public_post():
    """Normal user should NOT be able to delete others' public posts even if public"""
    assert can_delete_post(normal_user, others_public_post) == False
