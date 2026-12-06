import numpy as np
import matplotlib.pyplot as plt

def plot_completion(labels, passed, tested):
    numerators = np.asarray(passed, dtype=float)
    denominators = np.asarray(tested, dtype=float)
    rates = np.full(denominators.shape, np.nan)
    np.divide(numerators, denominators, out=rates, where=denominators > 0)
    fig, ax = plt.subplots()
    ax.bar(labels, rates, color="#287d8e")
    ax.set_ylim(0, 1)
    ax.set_xlabel("Group")
    ax.set_ylabel("Completion rate")
    ax.set_title("Completion with sample size")
    for index in range(len(labels)):
        if denominators[index] > 0:
            text = str(int(numerators[index])) + "/" + str(int(denominators[index]))
            height = float(rates[index])
        else:
            text = "N/A"
            height = 0.03
        ax.text(index, height, text, ha="center", va="bottom")
    fig.tight_layout()
    return fig, ax, rates
