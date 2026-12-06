import numpy as np

data = np.array([[6, 8], [10, 12], [14, 16]], dtype=float)
means = data.mean(axis=0)
centered = data - means
print(centered.tolist())
