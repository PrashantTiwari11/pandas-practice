"""
44_custom_rolling_window.py
Topic: Custom Rolling Window Functions with rolling().apply() and ewm() in Pandas
"""

import pandas as pd
import numpy as np

dates = pd.date_range("2026-01-01", periods=10, freq="D")
df = pd.DataFrame({
    "Date": dates,
    "Stock_Price": [100, 102, 101, 105, 108, 106, 110, 112, 111, 115]
})

# 1. Custom 3-day Weighted Moving Average (more weight on recent days)
weights = np.array([0.2, 0.3, 0.5])
df["WMA_3"] = (
    df["Stock_Price"]
    .rolling(window=3)
    .apply(lambda w: np.dot(w, weights), raw=True)
    .round(2)
)

# 2. Exponential Moving Average (EMA) using ewm()
df["EMA_3"] = df["Stock_Price"].ewm(span=3, adjust=False).mean().round(2)

# 3. Rolling 3-day Price Range (Max - Min)
df["Range_3"] = (
    df["Stock_Price"]
    .rolling(window=3)
    .apply(lambda w: w.max() - w.min(), raw=True)
)

print("Custom Rolling & Exponential Indicators:\n", df)
