import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

counts = np.array([[2, 9, 0], [3, 3, 4]])
fig, ax = plt.subplots()
sns.heatmap(counts, annot=True, fmt="d", cbar=False, ax=ax)
ax.set_xlabel("Slot")
ax.set_ylabel("Team")
print(len(ax.texts))
