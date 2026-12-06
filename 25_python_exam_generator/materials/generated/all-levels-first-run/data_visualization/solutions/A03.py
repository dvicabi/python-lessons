import matplotlib.pyplot as plt

days = [1, 2, 3, 4]
counts = [5, 4, 7, 5]
fig, ax = plt.subplots()
ax.plot(days, counts, marker="o")
ax.set_xlabel("Day")
ax.set_ylabel("Count")
ax.set_title("Daily observations")
print(len(ax.lines), ax.get_xlabel())
