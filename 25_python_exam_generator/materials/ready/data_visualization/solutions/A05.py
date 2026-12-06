import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def compare_mixes(df):
    work = df.copy()
    work["rate"] = work["passed"] / work["tested"]
    totals = work.groupby("method")[["passed", "tested"]].sum()
    summary = pd.DataFrame(index=["A", "B"])
    summary["observed"] = totals["passed"] / totals["tested"]
    summary["equal_mix"] = work.groupby("method")["rate"].mean()
    positions = np.arange(2)
    fig, ax = plt.subplots()
    ax.bar(positions - .18, summary["observed"], width=.36, label="Observed mix")
    ax.bar(positions + .18, summary["equal_mix"], width=.36, label="Equal level weights")
    ax.set_xticks(positions, ["A", "B"])
    ax.set_ylim(0, 1)
    ax.set_xlabel("Method")
    ax.set_ylabel("Success rate")
    ax.set_title("Reported rate depends on task mix")
    ax.legend()
    fig.tight_layout()
    return summary, fig, ax
