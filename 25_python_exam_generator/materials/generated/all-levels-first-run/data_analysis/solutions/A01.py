import numpy as np

generator = np.random.default_rng(172)
samples = generator.binomial(1, 0.8, size=480)
repeated = np.random.default_rng(172).binomial(1, 0.8, size=480)
print(samples.size)
print(bool(np.array_equal(samples, repeated)))
