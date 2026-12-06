import pandas as pd

def top_candidates(df, k):
    grouped = df.groupby(["region", "candidate"], as_index=False).agg(
        score=("score", "mean"), observations=("score", "count"))
    eligible = grouped.loc[grouped["observations"].ge(2)].copy()
    eligible["position"] = eligible.groupby("region")["score"].rank(method="min", ascending=False)
    selected = eligible.loc[eligible["position"].le(k)]
    return selected.sort_values(["region", "score", "candidate"], ascending=[True, False, True]).reset_index(drop=True)
