# basic sender


def dispatch(user_id, message, backend=None):
    """Dispatch notification."""
    if backend is not None:
        formatted_user = f"USER:{user_id}"
        formatted_message = f"[ALERT] {message}"
        backend.send(formatted_user, formatted_message)
    return {"status": "sent", "user": user_id}
