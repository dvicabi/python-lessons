import numpy as np

counts = np.array([8, 9, 16, 0], dtype=float)
seconds = np.array([2, 0, 4, 0], dtype=float)
rates = np.zeros_like(counts)
np.divide(counts, seconds, out=rates, where=seconds != 0)
print(rates.tolist())
