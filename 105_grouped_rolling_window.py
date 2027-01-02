"""
105_grouped_rolling_window.py
Topic: Computing Rolling Averages and Expanding Totals Within Groups in Pandas
"""

import pandas as pd

dates = pd.date_range("2026-12-01", periods=5, freq="D")
df = pd.DataFrame({
    "Store": ["Store_A"] * 5 + ["Store_B"] * 5,
    "Date": list(dates) * 2,
    "Sales": [120, 150, 135, 160, 180, 90, 110, 105, 130, 140]
}).sort_values(["Store", "Date"]).reset_index(drop=True)

# 1. 3-day rolling mean per store (use reset_index(level=0, drop=True) to align back)
df["Rolling_3D_Avg"] = (
    df.groupby("Store")["Sales"]
    .rolling(window=3, min_periods=1)
    .mean()
    .reset_index(level=0, drop=True)
    .round(2)
)

# 2. Expanding cumulative sum per store
df["Cumulative_Sales"] = df.groupby("Store")["Sales"].cumsum()

print("Grouped Rolling & Cumulative Sales:\n", df)
