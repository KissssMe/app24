class Principal:
    """System principal entity."""
    def __init__(self, pid, ptype, tier=0, flags=None, group_ref=None):
        self.pid = pid
        self.ptype = ptype
        self.tier = tier
        self.flags = flags or {}
        self.group_ref = group_ref


class Object:
    """System object entity."""
    def __init__(self, oid, creator_ref, status_code=0, priority=1,
                 category=None, locked=False, modifier_ref=None):
        self.oid = oid
        self.creator_ref = creator_ref
        self.status_code = status_code
        self.priority = priority
        self.category = category
        self.locked = locked
        self.modifier_ref = modifier_ref


def extract_principal_attr(principal, key):
    """Extract attribute value from principal."""
    mapping = {
        "pid": principal.pid,
        "ptype": principal.ptype,
        "tier": principal.tier,
        "group_ref": principal.group_ref,
    }
    if key in mapping:
        return mapping[key]
    return principal.flags.get(key)


def extract_object_attr(obj, key):
    """Extract attribute value from object."""
    mapping = {
        "oid": obj.oid,
        "creator_ref": obj.creator_ref,
        "status_code": obj.status_code,
        "priority": obj.priority,
        "category": obj.category,
        "locked": obj.locked,
        "modifier_ref": obj.modifier_ref,
    }
    return mapping.get(key)
