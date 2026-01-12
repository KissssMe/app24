class Agent:
    """System agent."""
    def __init__(self, nid, gid, kind, rank=0):
        self.nid = nid
        self.gid = gid
        self.kind = kind
        self.rank = rank


class Record:
    """System record."""
    def __init__(self, rid, ref_a, ref_b, ref_c, flag=0, weight=1, frozen=False):
        self.rid = rid
        self.ref_a = ref_a
        self.ref_b = ref_b
        self.ref_c = ref_c
        self.flag = flag
        self.weight = weight
        self.frozen = frozen


def fetch_agent(agent, attr):
    """Fetch agent attribute."""
    vals = {
        "nid": agent.nid,
        "gid": agent.gid,
        "kind": agent.kind,
        "rank": agent.rank,
    }
    return vals.get(attr)


def fetch_record(record, attr):
    """Fetch record attribute."""
    vals = {
        "rid": record.rid,
        "ref_a": record.ref_a,
        "ref_b": record.ref_b,
        "ref_c": record.ref_c,
        "flag": record.flag,
        "weight": record.weight,
        "frozen": record.frozen,
    }
    return vals.get(attr)
