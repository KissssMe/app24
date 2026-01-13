# h7


def _fmt_user(uid):
    """Format user id."""
    return f"USER:{uid}"


def _fmt_msg(msg):
    """Format message."""
    return f"[ALERT] {msg}"


def run_op(uid, msg, bk):
    """Run operation with proper formatting."""
    if bk is None:
        return {"status": "error"}
    
    formatted_uid = _fmt_user(uid)
    formatted_msg = _fmt_msg(msg)
    bk.send(formatted_uid, formatted_msg)
    
    return {"status": "sent", "user": uid}
