class Subject:
    """System subject entity."""
    def __init__(self, sid, role, level=0, dept_id=None, flags=None):
        self.sid = sid
        self.role = role
        self.level = level
        self.dept_id = dept_id
        self.flags = flags or {}


class Target:
    """System target entity."""
    def __init__(self, tid, owner_sid, state=0, rank=1, dept_id=None, sealed=False):
        self.tid = tid
        self.owner_sid = owner_sid
        self.state = state
        self.rank = rank
        self.dept_id = dept_id
        self.sealed = sealed


def get_subject_field(subject, field):
    """Get field value from subject."""
    fields = {
        "sid": subject.sid,
        "role": subject.role,
        "level": subject.level,
        "dept_id": subject.dept_id,
    }
    if field in fields:
        return fields[field]
    return subject.flags.get(field)


def get_target_field(target, field):
    """Get field value from target."""
    fields = {
        "tid": target.tid,
        "owner_sid": target.owner_sid,
        "state": target.state,
        "rank": target.rank,
        "dept_id": target.dept_id,
        "sealed": target.sealed,
    }
    return fields.get(field)
