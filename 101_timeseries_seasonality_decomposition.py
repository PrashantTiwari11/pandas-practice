"""
101_timeseries_seasonality_decomposition.py
Topic: Simple Additive Trend, Seasonal, and Residual Decomposition in Pandas
"""

import pandas as pd
import numpy as np

# Generate 24 months of sales with upward trend and clear quarterly seasonality
dates = pd.date_range("2025-01-01", periods=24, freq="MS")
trend_base = np.linspace(100, 146, 24)
seasonal_pattern = np.array([15, -10, -5, 0] * 6)
rng = np.random.default_rng(42)
noise = rng.normal(0, 3, 24).round(1)

df = pd.DataFrame({
    "Sales": (trend_base + seasonal_pattern + noise).round(1)
}, index=dates)

# 1. Estimate trend using a centered 4-period rolling average
df["Trend"] = df["Sales"].rolling(window=4, center=True).mean().round(1)

# 2. Detrend series to isolate seasonal + residual component
df["Detrended"] = (df["Sales"] - df["Trend"]).round(1)

# 3. Estimate average seasonal effect by quarter
df["Quarter"] = df.index.quarter
seasonal_avg = df.groupby("Quarter")["Detrended"].transform("mean").round(1)
df["Seasonal"] = seasonal_avg

# 4. Residual (unexplained noise)
df["Residual"] = (df["Sales"] - df["Trend"] - df["Seasonal"]).round(1)

print("Additive Time-Series Decomposition (First 12 Months):\n", df.head(12))
