import pandas as pd
import matplotlib.pyplot as plt

def plot_daily_signal(df, start, end):
    work = df.copy()
    work["day"] = pd.to_datetime(work["day"]).dt.normalize()
    means = work.groupby("day")["value"].mean()
    calendar = pd.date_range(start, end, freq="D", name="day")
    daily = means.reindex(calendar)
    fig, ax = plt.subplots()
    ax.plot(daily.index, daily.to_numpy(), marker="o", color="#287d8e")
    ax.set_xlabel("Day")
    ax.set_ylabel("Daily mean signal")
    ax.set_title("Daily measurements; gaps remain missing")
    fig.autofmt_xdate()
    fig.tight_layout()
    return daily, fig, ax
