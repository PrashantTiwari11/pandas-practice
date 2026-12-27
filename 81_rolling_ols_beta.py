"""
81_rolling_ols_beta.py
Topic: Computing Rolling Linear Slope / Beta Between Two Series in Pandas
"""

import pandas as pd
import numpy as np

dates = pd.date_range("2026-12-01", periods=10, freq="D")
df = pd.DataFrame({
    "Market_Return": [0.010, -0.005, 0.015, 0.008, -0.012, 0.020, 0.004, -0.006, 0.011, 0.014],
    "Stock_Return":  [0.013, -0.008, 0.019, 0.010, -0.015, 0.026, 0.005, -0.009, 0.014, 0.018]
}, index=dates)

# Beta = Cov(Stock, Market) / Var(Market) over a 5-day rolling window
window = 5
rolling_cov = df["Stock_Return"].rolling(window).cov(df["Market_Return"])
rolling_var = df["Market_Return"].rolling(window).var()

df["Rolling_Beta_5D"] = (rolling_cov / rolling_var).round(3)

print("5-Day Rolling Stock Beta vs. Market:\n", df)
