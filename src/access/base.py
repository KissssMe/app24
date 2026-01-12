class Actor:
    """Represents an entity that performs actions."""
    def __init__(self, actor_id, role, flags=None):
        self.id = actor_id
        self.role = role
        self.flags = flags or {}


class Resource:
    """Represents a target of an action."""
    def __init__(self, resource_id, owner_id, archived=False, level=0):
        self.id = resource_id
        self.owner_id = owner_id
        self.archived = archived
        self.level = level


def get_actor_attribute(actor, attr_name):
    """Retrieve attribute from actor entity."""
    if attr_name == "role":
        return actor.role
    elif attr_name == "id":
        return actor.id
    elif attr_name in actor.flags:
        return actor.flags[attr_name]
    return None


def get_resource_attribute(resource, attr_name):
    """Retrieve attribute from resource entity."""
    if attr_name == "owner_id":
        return resource.owner_id
    elif attr_name == "archived":
        return resource.archived
    elif attr_name == "level":
        return resource.level
    return None
