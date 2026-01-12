from src.access.rules import apply_ownership_rule, apply_level_rule, apply_archive_rule


def evaluate_access(actor, resource, action):
    """
    Evaluate access based on action type.

    Actions:
    - "read": requires level rule + archive rule
    - "write": requires ownership rule + archive rule
    - "delete": requires ownership rule only
    """
    if action == "read":
        return apply_level_rule(actor, resource) and apply_archive_rule(actor, resource)
    elif action == "write":
        return apply_ownership_rule(actor, resource) and apply_archive_rule(actor, resource)
    elif action == "delete":
        return apply_ownership_rule(actor, resource)
    return False
