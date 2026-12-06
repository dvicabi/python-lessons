import matplotlib.pyplot as plt
import seaborn as sns

def plot_distributions(df):
    fig, ax = plt.subplots()
    order = ["A", "B"]
    sns.boxplot(data=df, x="group", y="value", order=order, color="#b9dfe4", ax=ax)
    sns.stripplot(data=df, x="group", y="value", order=order, jitter=False, color="#18374a", size=6, ax=ax)
    ax.set_xlabel("Group")
    ax.set_ylabel("Measured value")
    ax.set_title("Distribution and individual observations")
    fig.tight_layout()
    return fig, ax
