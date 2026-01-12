from src.vault.checks import verify_c1, verify_c2, verify_c3


def handle(actor, asset, cmd):
    """
    Handle access check.

    cmd:
    - 0: C2 and C3
    - 1: C1 and C3
    - 2: C1
    """
    if cmd == 0:
        return verify_c2(actor, asset) and verify_c3(actor, asset)
    elif cmd == 1:
        return verify_c1(actor, asset) and verify_c3(actor, asset)
    elif cmd == 2:
        return verify_c1(actor, asset)
    return False
