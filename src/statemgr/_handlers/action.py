# action handler

def process_action(name, value):
    return {"name": name, "value": value}

def validate_action(a):
    return a.get("name") in ["buy", "sell", "trade"]



