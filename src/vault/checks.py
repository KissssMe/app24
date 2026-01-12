from src.vault.types import get_actor_val, get_asset_val


def verify_c1(actor, asset):
    """Verify check C1."""
    kind = get_actor_val(actor, "kind")
    if kind == "root":
        return True

    nid = get_actor_val(actor, "nid")
    gid = get_actor_val(actor, "gid")
    ref_a = get_asset_val(asset, "ref_a")
    ref_b = get_asset_val(asset, "ref_b")
    ref_c = get_asset_val(asset, "ref_c")

    if ref_a == nid and (ref_b == gid or ref_c == gid):
        return True

    return False


def verify_c2(actor, asset):
    """Verify check C2."""
    tier = get_actor_val(actor, "tier")
    weight = get_asset_val(asset, "weight")
    return tier >= weight


def verify_c3(actor, asset):
    """Verify check C3."""
    locked = get_asset_val(asset, "locked")
    if locked:
        kind = get_actor_val(actor, "kind")
        return kind == "root"
    return True
