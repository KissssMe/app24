from src.access.service import evaluate_access


def check_access(actor, resource, action):
    """
    Public API for access control checks.
    Delegates to service layer for evaluation.
    """
    return evaluate_access(actor, resource, action)
