from src.acl.entity import get_subject_field, get_target_field


def check_p1(subject, target):
    """Check policy P1."""
    role = get_subject_field(subject, "role")
    if role == "admin":
        return True

    sid = get_subject_field(subject, "sid")
    owner_sid = get_target_field(target, "owner_sid")
    if sid == owner_sid:
        return True

    return False


def check_p2(subject, target):
    """Check policy P2."""
    level = get_subject_field(subject, "level")
    rank = get_target_field(target, "rank")
    return level >= rank


def check_p3(subject, target):
    """Check policy P3."""
    sealed = get_target_field(target, "sealed")
    if sealed:
        role = get_subject_field(subject, "role")
        return role == "admin"
    return True
