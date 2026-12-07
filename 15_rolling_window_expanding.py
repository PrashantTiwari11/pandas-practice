"""
15_rolling_window_expanding.py
Topic: Rolling Windows, Expanding Sums, and Percentage Change in Pandas
"""

import pandas as pd

data = {
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "Daily_Sales": [100, 120, 110, 150, 170, 200, 180]
}

df = pd.DataFrame(data)

# 1. 3-day Moving Average using rolling()
df["3_Day_Moving_Avg"] = df["Daily_Sales"].rolling(window=3).mean().round(2)

# 2. Cumulative Sum using expanding() (or cumsum())
df["Cumulative_Sales"] = df["Daily_Sales"].expanding().sum()

# 3. Day-over-day difference and percentage growth
df["Daily_Diff"] = df["Daily_Sales"].diff()
df["Pct_Change"] = (df["Daily_Sales"].pct_change() * 100).round(2)

print("Time-Series Metrics:\n", df)
