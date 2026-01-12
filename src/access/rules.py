from src.access.base import get_actor_attribute, get_resource_attribute


def apply_ownership_rule(actor, resource):
    """
    Apply rule R1: ownership-based access.
    Returns True if rule grants access.
    """
    actor_role = get_actor_attribute(actor, "role")
    if actor_role == "admin":
        return True

    # Check ownership condition
    actor_id = get_actor_attribute(actor, "id")
    owner_id = get_resource_attribute(resource, "owner_id")
    if actor_id == owner_id:
        return True

    return False


def apply_level_rule(actor, resource):
    """
    Apply rule R2: level-based access.
    Returns True if actor level >= resource level.
    """
    actor_level = get_actor_attribute(actor, "level") or 0
    res_level = get_resource_attribute(resource, "level")
    return actor_level >= res_level


def apply_archive_rule(actor, resource):
    """
    Apply rule R3: archived resource access.
    Only admins can access archived resources.
    """
    res_archived = get_resource_attribute(resource, "archived")
    if not res_archived:
        return True
    actor_role = get_actor_attribute(actor, "role")
    return actor_role == "admin"
