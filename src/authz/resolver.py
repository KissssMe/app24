from src.authz.policy import eval_policy_p1, eval_policy_p2, eval_policy_p3, eval_policy_p4


def resolve_permission(principal, obj, op_code):
    """
    Resolve permission for operation.

    op_code mapping:
    - 1: requires P2 + P3
    - 2: requires P1 + P3
    - 3: requires P1 only
    """
    if op_code == 1:
        return eval_policy_p2(principal, obj) and eval_policy_p3(principal, obj)
    elif op_code == 2:
        return eval_policy_p1(principal, obj) and eval_policy_p3(principal, obj)
    elif op_code == 3:
        return eval_policy_p1(principal, obj)
    return False
