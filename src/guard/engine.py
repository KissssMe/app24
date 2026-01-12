from src.guard.rule import check_r1, check_r2, check_r3


def evaluate(node, item, mode):
    """
    Evaluate access.

    mode:
    - 0: R2 and R3
    - 1: R1 and R3
    - 2: R1
    """
    if mode == 0:
        return check_r2(node, item) and check_r3(node, item)
    elif mode == 1:
        return check_r1(node, item) and check_r3(node, item)
    elif mode == 2:
        return check_r1(node, item)
    return False
