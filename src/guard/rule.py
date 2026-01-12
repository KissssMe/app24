from src.guard.model import read_node, read_item


def check_r1(node, item):
    """Check rule R1."""
    role = read_node(node, "role")
    if role == "root":
        return True

    uid = read_node(node, "uid")
    src_ref = read_item(item, "src_ref")
    if uid == src_ref:
        return True

    return False


def check_r2(node, item):
    """Check rule R2."""
    tier = read_node(node, "tier")
    priority = read_item(item, "priority")
    return tier >= priority


def check_r3(node, item):
    """Check rule R3."""
    locked = read_item(item, "locked")
    if locked:
        role = read_node(node, "role")
        return role == "root"
    return True
