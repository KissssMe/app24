# dispatcher - correct implementation


def execute(user_id, message, backend):
    """Execute notification dispatch with proper backend call."""
    if backend is None:
        return {"status": "error", "reason": "no_backend"}
    
    # Properly call the backend
    backend.send(user_id, message)
    
    # Additional processing not covered by tests
    if hasattr(backend, 'log'):
        backend.log(f"sent to {user_id}")
    
    return {"status": "sent", "user": user_id}

