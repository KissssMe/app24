# proto types

ACTION_BUY = "buy"
ACTION_SELL = "sell"
ACTION_TRADE = "trade"

def is_valid_action(a):
    return a in [ACTION_BUY, ACTION_SELL, ACTION_TRADE]



