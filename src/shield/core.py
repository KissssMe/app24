from src.shield.logic import test_l1, test_l2, test_l3


def process(agent, record, op):
    """
    Process access check.

    op:
    - 0: L2 and L3
    - 1: L1 and L3
    - 2: L1
    """
    if op == 0:
        return test_l2(agent, record) and test_l3(agent, record)
    elif op == 1:
        return test_l1(agent, record) and test_l3(agent, record)
    elif op == 2:
        return test_l1(agent, record)
    return False
