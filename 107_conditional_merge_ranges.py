"""
107_conditional_merge_ranges.py
Topic: Matching Transactions to Active Date-Range Pricing Tiers (Range Join)
"""

import pandas as pd

orders = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104],
    "Product": ["Laptop", "Laptop", "Monitor", "Monitor"],
    "Order_Date": pd.to_datetime(["2026-11-05", "2026-11-20", "2026-11-10", "2026-12-05"]),
    "Qty": [2, 1, 3, 2]
})

promo_tiers = pd.DataFrame({
    "Product": ["Laptop", "Laptop", "Monitor", "Monitor"],
    "Start_Date": pd.to_datetime(["2026-11-01", "2026-11-15", "2026-11-01", "2026-12-01"]),
    "End_Date": pd.to_datetime(["2026-11-14", "2026-11-30", "2026-11-30", "2026-12-31"]),
    "Unit_Price": [52000, 55000, 13500, 14500],
    "Promo_Tag": ["Diwali_Sale", "Regular", "Festive", "Year_End"]
})

# Merge on Product, then filter to keep only the matching active date window
matched = (
    orders.merge(promo_tiers, on="Product", how="left")
    .query("Order_Date >= Start_Date and Order_Date <= End_Date")
    .assign(Order_Total=lambda d: d["Qty"] * d["Unit_Price"])
    .drop(columns=["Start_Date", "End_Date"])
    .reset_index(drop=True)
)

print("Orders Matched to Active Date-Range Pricing:\n", matched)
