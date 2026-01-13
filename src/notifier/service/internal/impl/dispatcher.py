# dispatcher


def execute(user_id, message, backend):
    """Execute notification dispatch."""
    if backend is None:
        return {"status": "error", "reason": "no_backend"}
    
    # Use the internal transmission method
    backend._xmit_v2(user_id, message)
    
    return {"status": "sent", "user": user_id}
