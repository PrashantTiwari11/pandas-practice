"""
69_rolling_expanding_quantiles.py
Topic: Rolling & Expanding Quantiles, Ranks, and Volatility Bands in Pandas
"""

import pandas as pd

dates = pd.date_range("2026-01-01", periods=10, freq="D")
df = pd.DataFrame({
    "Date": dates,
    "Response_Time_ms": [120, 135, 128, 150, 210, 145, 138, 195, 160, 142]
}).set_index("Date")

# 1. 4-day rolling median (50th percentile) and 90th percentile latency
df["Rolling_P50"] = df["Response_Time_ms"].rolling(window=4).quantile(0.50).round(1)
df["Rolling_P90"] = df["Response_Time_ms"].rolling(window=4).quantile(0.90).round(1)

# 2. Expanding (cumulative) maximum and percentile rank
df["Expanding_Max"] = df["Response_Time_ms"].expanding().max()
df["Expanding_Pct_Rank"] = (df["Response_Time_ms"].expanding().rank(pct=True) * 100).round(1)

print("Latency Quantile & Volatility Tracking:\n", df)
