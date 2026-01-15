# Main processor

from .sender.basic_sender import dispatch


def send_alert(user_id, message, backend=None):
    """Send alert to user."""
    return dispatch(user_id, message, backend)



