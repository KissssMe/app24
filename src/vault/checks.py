from src.vault.types import get_actor_val, get_asset_val


def verify_c1(actor, asset):
    """Verify check C1."""
    kind = get_actor_val(actor, "kind")
    if kind == "root":
        return True

    flag = get_asset_val(asset, "flag")
    if flag == 0:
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
