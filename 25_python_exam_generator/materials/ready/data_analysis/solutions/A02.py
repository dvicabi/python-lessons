import numpy as np

def compare_capacity(seed, trials, days, rate):
    rng = np.random.default_rng(seed)
    demand = rng.poisson(rate, size=(trials, days))
    capacity_b = np.full(demand.shape, 5)
    capacity_b[:, 1:] = np.where(demand[:, :-1] >= 6, 7, 5)
    unmet_a = np.maximum(demand - 5, 0).sum(axis=1)
    unmet_b = np.maximum(demand - capacity_b, 0).sum(axis=1)
    mean_gain = float((unmet_a - unmet_b).mean())
    return demand, unmet_a, unmet_b, mean_gain
