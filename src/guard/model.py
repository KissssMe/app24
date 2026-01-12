class Node:
    """System node entity."""
    def __init__(self, uid, gid, role, tier=0, flags=None):
        self.uid = uid
        self.gid = gid
        self.role = role
        self.tier = tier
        self.flags = flags or {}


class Item:
    """System item entity."""
    def __init__(self, iid, src_ref, mod_ref, grp_ref, status=0, priority=1, locked=False):
        self.iid = iid
        self.src_ref = src_ref
        self.mod_ref = mod_ref
        self.grp_ref = grp_ref
        self.status = status
        self.priority = priority
        self.locked = locked


def read_node(node, key):
    """Read field from node."""
    m = {
        "uid": node.uid,
        "gid": node.gid,
        "role": node.role,
        "tier": node.tier,
    }
    if key in m:
        return m[key]
    return node.flags.get(key)


def read_item(item, key):
    """Read field from item."""
    m = {
        "iid": item.iid,
        "src_ref": item.src_ref,
        "mod_ref": item.mod_ref,
        "grp_ref": item.grp_ref,
        "status": item.status,
        "priority": item.priority,
        "locked": item.locked,
    }
    return m.get(key)
