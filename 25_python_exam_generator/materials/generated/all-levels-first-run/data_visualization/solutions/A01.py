import matplotlib.pyplot as plt

before = [8, 10, 10]
after = [6, 8, 8]
fig, axes = plt.subplots(1, 2, sharey=True)
axes[0].bar([0, 1, 2], before)
axes[1].bar([0, 1, 2], after)
axes[0].set_title("Before")
axes[1].set_title("After")
print(len(axes[0].patches), len(axes[1].patches))
