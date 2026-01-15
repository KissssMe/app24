# legacy support

def old_calc(base, ops):
    r = base
    for o in ops:
        r += o[1] if o[0] == "sell" else -o[1]
    return r



