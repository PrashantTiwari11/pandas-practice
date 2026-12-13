"""
31_merge_asof_cross_join.py
Topic: Time-Based Nearest Matching with pd.merge_asof() and Cross Joins in Pandas
"""

import pandas as pd

# 1. Time-series nearest match using pd.merge_asof()
trades = pd.DataFrame({
    "Time": pd.to_datetime(["2026-01-10 09:31:00", "2026-01-10 09:35:00", "2026-01-10 09:42:00"]),
    "Ticker": ["TCS", "TCS", "TCS"],
    "Quantity": [10, 25, 15]
})

quotes = pd.DataFrame({
    "Time": pd.to_datetime(["2026-01-10 09:30:00", "2026-01-10 09:34:00", "2026-01-10 09:40:00"]),
    "Ticker": ["TCS", "TCS", "TCS"],
    "Quote_Price": [3850.0, 3862.5, 3858.0]
})

matched_trades = pd.merge_asof(
    trades.sort_values("Time"),
    quotes.sort_values("Time"),
    on="Time",
    by="Ticker",
    direction="backward"
)
print("As-Of Matched Trades (Latest Prior Quote):\n", matched_trades)

# 2. Cartesian product (Cross Join) for SKU combinations
sizes = pd.DataFrame({"Size": ["S", "M", "L"]})
colors = pd.DataFrame({"Color": ["Black", "Navy"]})

sku_matrix = pd.merge(sizes, colors, how="cross")
sku_matrix["SKU"] = sku_matrix["Size"] + "-" + sku_matrix["Color"].str.upper()
print("\nGenerated SKU Matrix (Cross Join):\n", sku_matrix)
