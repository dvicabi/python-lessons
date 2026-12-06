import numpy as np
import pandas as pd

def daily_usage(df, start, end):
    work = df.copy()
    work["recorded_at"] = pd.to_datetime(work["recorded_at"], errors="coerce", format="mixed")
    work["units"] = pd.to_numeric(work["units"], errors="coerce")
    valid = work["recorded_at"].notna() & np.isfinite(work["units"]) & work["units"].ge(0)
    work = work.loc[valid].copy()
    work["day"] = work["recorded_at"].dt.normalize()
    daily = work.groupby("day")["units"].sum()
    calendar = pd.date_range(start=start, end=end, freq="D", name="day")
    return daily.reindex(calendar).astype(float)
