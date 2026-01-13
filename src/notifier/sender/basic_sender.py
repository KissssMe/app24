# basic sender


def dispatch(user_id, message, backend=None):
    """Dispatch notification."""
    if backend is not None:
        backend.send(user_id, message)
    return {"status": "sent", "user": user_id}
