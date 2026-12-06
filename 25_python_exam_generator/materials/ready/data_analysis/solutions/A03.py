import numpy as np

def soft_threshold(x, tau):
    values = np.asarray(x, dtype=float)
    transformed = np.sign(values) * np.maximum(np.abs(values) - tau, 0)
    return np.where(np.isfinite(values), transformed, np.nan)
