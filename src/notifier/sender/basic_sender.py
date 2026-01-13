# basic sender


def dispatch(user_id, message, backend=None):
    """Dispatch notification."""
    if backend is not None:
        # Bug: 直接传原始参数，没有格式化
        backend.send(user_id, message)
    return {"status": "sent", "user": user_id}
