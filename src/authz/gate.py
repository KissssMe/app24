from src.authz.resolver import resolve_permission


def check_gate(principal, obj, op_code):
    """Gate check entry point."""
    return resolve_permission(principal, obj, op_code)
