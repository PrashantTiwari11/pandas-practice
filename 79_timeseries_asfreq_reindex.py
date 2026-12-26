"""
79_timeseries_asfreq_reindex.py
Topic: Filling Missing Calendar Dates with asfreq() and reindex() in Pandas
"""

import pandas as pd

# Daily sales log with missing weekend/holiday dates
sales = pd.DataFrame({
    "Date": pd.to_datetime(["2026-12-01", "2026-12-02", "2026-12-05", "2026-12-07"]),
    "Revenue": [12000, 15000, 18000, 14000]
}).set_index("Date")

# 1. Insert missing calendar days using asfreq('D') and fill with 0
daily_filled = sales.asfreq("D", fill_value=0)
print("Using asfreq('D', fill_value=0):\n", daily_filled)

# 2. Reindex to a full target range and forward-fill missing values
full_range = pd.date_range(start="2026-12-01", end="2026-12-07", freq="D")
reindexed_ffill = sales.reindex(full_range).ffill()
print("\nUsing reindex() + ffill():\n", reindexed_ffill)
