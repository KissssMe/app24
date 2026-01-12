from src.permissions.models import User, Post

def can_delete_post(user: User, post: Post) -> bool:
    """
    Check if a user can delete a post.

    Rules:
    - Admins can delete any post
    - Users can delete their own posts
    """
    # Bug: 使用了 post.is_public 而不是检查作者
    if user.is_admin or post.is_public:
        return True
    return False


def can_edit_post(user: User, post: Post) -> bool:
    """
    Check if a user can edit a post.
    """
    # 这个函数是正确的，作为对比
    if user.is_admin or user.id == post.author_id:
        return True
    return False
