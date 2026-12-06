import pandas as pd

def district_report(results, schools):
    joined = results.merge(schools, on="school_id", how="left", validate="many_to_one")
    joined["district"] = joined["district"].fillna("unmapped")
    report = joined.groupby("district", sort=True)[["passed", "tested"]].sum()
    denominator = report["tested"].where(report["tested"].ne(0))
    report["rate"] = report["passed"] / denominator
    return report
