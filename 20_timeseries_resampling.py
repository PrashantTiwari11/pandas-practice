"""
20_timeseries_resampling.py
Topic: Time-Series Indexing, Resampling, and Frequency Conversion in Pandas
"""

import pandas as pd
import numpy as np

# Generate 14 days of daily website traffic data
dates = pd.date_range(start="2026-01-01", periods=14, freq="D")
np.random.seed(42)
visitors = np.random.randint(200, 600, size=14)

ts_df = pd.DataFrame({"Date": dates, "Visitors": visitors}).set_index("Date")
print("Daily Traffic Data:\n", ts_df.head(7))

# 1. Downsample daily data to weekly totals and averages
weekly_summary = ts_df.resample("W").agg(
    Total_Visitors=("Visitors", "sum"),
    Avg_Daily_Visitors=("Visitors", "mean")
).round(1)

print("\nWeekly Resampled Summary:\n", weekly_summary)

# 2. Shift values to compare with the previous day
ts_df["Prev_Day_Visitors"] = ts_df["Visitors"].shift(1)
ts_df["Day_Over_Day_Change"] = ts_df["Visitors"] - ts_df["Prev_Day_Visitors"]
print("\nWith Lagged Comparison:\n", ts_df.head(5))
