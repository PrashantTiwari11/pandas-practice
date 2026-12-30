"""
93_sliding_window_lag_features.py
Topic: Creating Lag, Lead, and Rolling Features for ML Forecasting in Pandas
"""

import pandas as pd

dates = pd.date_range("2026-12-01", periods=10, freq="D")
df = pd.DataFrame({
    "Date": dates,
    "Daily_Sales": [120, 135, 128, 145, 160, 152, 175, 180, 168, 190]
}).set_index("Date")

# 1. Lag features (past values as predictors)
df["Lag_1"] = df["Daily_Sales"].shift(1)
df["Lag_2"] = df["Daily_Sales"].shift(2)

# 2. Rolling mean of past values only (shift first to avoid data leakage)
df["Rolling_3D_Prev_Mean"] = df["Daily_Sales"].shift(1).rolling(3).mean().round(1)

# 3. Lead feature (next day's sales as prediction target)
df["Target_Next_Day"] = df["Daily_Sales"].shift(-1)

print("Supervised ML Forecasting Feature Table:\n", df)
