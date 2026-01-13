# basic sender


def dispatch(user_id, message, backend=None):
    """Dispatch notification."""
    return {"status": "sent", "user": user_id}
