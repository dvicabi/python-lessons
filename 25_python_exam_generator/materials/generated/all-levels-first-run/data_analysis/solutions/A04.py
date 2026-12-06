import pandas as pd

orders = pd.DataFrame({'product': ['p1', 'p3', 'p2'], 'units': [2, 4, 6]})
catalog = pd.DataFrame({'product': ['p1', 'p2'], 'category': ['office', 'lab']})
joined = orders.merge(catalog, on="product", how="left", sort=False, validate="many_to_one")
joined["category"] = joined["category"].fillna("unknown")
print(joined["category"].tolist())
