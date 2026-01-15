# math operations

def weighted_sum(values, weights):
    return sum(v * w for v, w in zip(values, weights))

def decay(value, rate):
    return value * (1 - rate)



