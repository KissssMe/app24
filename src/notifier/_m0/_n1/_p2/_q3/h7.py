# h7


def _prep(uid, msg):
    """Prepare data."""
    return {
        "r": uid,
        "c": msg,
        "p": "n" if len(msg) < 50 else "h",
    }


def run_op(uid, msg, bk):
    """Run operation."""
    if bk is None:
        return {"status": "error"}
    
    d = _prep(uid, msg)
    bk._xmit_v2(d["r"], d["c"])
    
    return {"status": "sent", "user": uid}

