"""
66_rolling_correlation_covariance.py
Topic: Rolling Correlation and Covariance Between Time-Series Assets in Pandas
"""

import pandas as pd
import numpy as np

dates = pd.date_range("2026-01-01", periods=10, freq="D")
df = pd.DataFrame({
    "Stock_A": [100, 102, 105, 103, 108, 112, 110, 115, 118, 121],
    "Stock_B": [200, 203, 210, 208, 215, 225, 220, 232, 238, 244]
}, index=dates)

# Calculate daily percentage returns
returns = df.pct_change().dropna()

# 1. 4-day rolling Pearson correlation between Stock_A and Stock_B
rolling_corr = returns["Stock_A"].rolling(window=4).corr(returns["Stock_B"])

# 2. 4-day rolling covariance
rolling_cov = returns["Stock_A"].rolling(window=4).cov(returns["Stock_B"])

summary = pd.DataFrame({
    "Return_A": (returns["Stock_A"] * 100).round(2),
    "Return_B": (returns["Stock_B"] * 100).round(2),
    "Rolling_Corr_4D": rolling_corr.round(3),
    "Rolling_Cov_4D": rolling_cov.round(6)
})

print("Rolling Correlation & Covariance Analysis:\n", summary)
