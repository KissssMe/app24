from src.acl.policy import check_p1, check_p2, check_p3


def resolve(subject, target, action):
    """
    Resolve access for action.

    action mapping:
    - 0: P2 and P3
    - 1: P1 and P3
    - 2: P1
    """
    if action == 0:
        return check_p2(subject, target) and check_p3(subject, target)
    elif action == 1:
        return check_p1(subject, target) and check_p3(subject, target)
    elif action == 2:
        return check_p1(subject, target)
    return False
