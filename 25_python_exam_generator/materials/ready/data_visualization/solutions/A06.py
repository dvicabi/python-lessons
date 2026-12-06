import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def waiting_dashboard(df):
    work = df.copy()
    work["wait"] = pd.to_numeric(work["wait"], errors="coerce")
    work["service"] = pd.to_numeric(work["service"], errors="coerce")
    valid = (work["branch"].isin(["A", "B"]) & np.isfinite(work["wait"])
             & np.isfinite(work["service"]) & work["wait"].between(0, 30)
             & work["service"].gt(0))
    clean = work.loc[valid].drop_duplicates("visit_id", keep="first").copy()
    removed = len(df) - len(clean)
    fig, axes = plt.subplots(1, 2, figsize=(11, 4))
    palette = {"A": "#287d8e", "B": "#bc6b37"}
    if not clean.empty:
        sns.histplot(data=clean, x="wait", hue="branch", hue_order=["A", "B"],
                     bins=[0, 5, 10, 15, 20, 25, 30], stat="probability", common_norm=False,
                     element="step", fill=False, palette=palette, ax=axes[0])
        sns.scatterplot(data=clean, x="wait", y="service", hue="branch", hue_order=["A", "B"],
                        palette=palette, ax=axes[1])
    else:
        axes[0].text(.5, .5, "No valid visits", ha="center", transform=axes[0].transAxes)
        axes[1].text(.5, .5, "No valid visits", ha="center", transform=axes[1].transAxes)
    axes[0].set_xlabel("Wait (minutes)")
    axes[0].set_ylabel("Within-branch proportion")
    axes[0].set_title("Same bins, separate normalization")
    axes[1].set_xlabel("Wait (minutes)")
    axes[1].set_ylabel("Service (minutes)")
    axes[1].set_title("Association in recorded visits")
    fig.tight_layout()
    return clean, removed, fig, axes
