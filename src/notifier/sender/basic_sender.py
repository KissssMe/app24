# basic sender


def dispatch(user_id, message, backend=None):
    """Dispatch notification."""
    # Bug: does not call backend.send() at all
    # Just returns a dummy result
    return {"status": "sent", "user": user_id}

