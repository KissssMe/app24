from src.shield.data import fetch_agent, fetch_record


def test_l1(agent, record):
    """Test logic L1."""
    kind = fetch_agent(agent, "kind")
    if kind == "super":
        return True

    nid = fetch_agent(agent, "nid")
    ref_a = fetch_record(record, "ref_a")
    if nid == ref_a:
        return True

    return False


def test_l2(agent, record):
    """Test logic L2."""
    rank = fetch_agent(agent, "rank")
    weight = fetch_record(record, "weight")
    return rank >= weight


def test_l3(agent, record):
    """Test logic L3."""
    frozen = fetch_record(record, "frozen")
    if frozen:
        kind = fetch_agent(agent, "kind")
        return kind == "super"
    return True
