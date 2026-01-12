from src.authz.entity import extract_principal_attr, extract_object_attr


def eval_policy_p1(principal, obj):
    """Evaluate policy P1."""
    ptype = extract_principal_attr(principal, "ptype")
    if ptype == "super":
        return True

    status = extract_object_attr(obj, "status_code")
    if status == 0:
        return True

    return False


def eval_policy_p2(principal, obj):
    """Evaluate policy P2."""
    tier = extract_principal_attr(principal, "tier")
    priority = extract_object_attr(obj, "priority")
    return tier >= priority


def eval_policy_p3(principal, obj):
    """Evaluate policy P3."""
    locked = extract_object_attr(obj, "locked")
    if locked:
        ptype = extract_principal_attr(principal, "ptype")
        return ptype == "super"
    return True


def eval_policy_p4(principal, obj):
    """Evaluate policy P4."""
    ptype = extract_principal_attr(principal, "ptype")
    if ptype == "super":
        return True
    pid = extract_principal_attr(principal, "pid")
    creator = extract_object_attr(obj, "creator_ref")
    return pid == creator
