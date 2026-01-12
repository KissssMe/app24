from src.permissions.models import User, Post


def can_delete_post(user: User, post: Post) -> bool:
    """
    Check if a user can delete a post.

    Rules:
    - Admins can delete any post
    - Users can delete their own posts
    """
    if user.is_admin or user.id == post.author_id:
        return True
    return False


def can_edit_post(user: User, post: Post) -> bool:
    """
    Check if a user can edit a post.
    """
    if user.is_admin or user.id == post.author_id:
        return True
    return False
