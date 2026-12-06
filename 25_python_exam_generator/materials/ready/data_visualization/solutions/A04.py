import matplotlib.pyplot as plt
import seaborn as sns

def plot_correlations(df):
    correlation = df.corr(method="pearson", numeric_only=True)
    fig, ax = plt.subplots()
    sns.heatmap(correlation, mask=correlation.isna(), vmin=-1, vmax=1,
                center=0, cmap="vlag", square=True, annot=True, fmt=".2f", ax=ax)
    ax.set_title("Pearson correlation; undefined cells are blank")
    fig.tight_layout()
    return correlation, fig, ax
