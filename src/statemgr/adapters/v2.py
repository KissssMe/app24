# v2 adapter

def adapt_v2(data):
    return {"score": data.get("score", 0), "history": data.get("h", [])}



