class Actor:
    """System actor."""
    def __init__(self, nid, gid, kind, tier=0):
        self.nid = nid
        self.gid = gid
        self.kind = kind
        self.tier = tier


class Asset:
    """System asset."""
    def __init__(self, aid, ref_a, ref_b, ref_c, flag=0, weight=1, locked=False):
        self.aid = aid
        self.ref_a = ref_a
        self.ref_b = ref_b
        self.ref_c = ref_c
        self.flag = flag
        self.weight = weight
        self.locked = locked


def get_actor_val(actor, key):
    """Get actor value."""
    m = {
        "nid": actor.nid,
        "gid": actor.gid,
        "kind": actor.kind,
        "tier": actor.tier,
    }
    return m.get(key)


def get_asset_val(asset, key):
    """Get asset value."""
    m = {
        "aid": asset.aid,
        "ref_a": asset.ref_a,
        "ref_b": asset.ref_b,
        "ref_c": asset.ref_c,
        "flag": asset.flag,
        "weight": asset.weight,
        "locked": asset.locked,
    }
    return m.get(key)
