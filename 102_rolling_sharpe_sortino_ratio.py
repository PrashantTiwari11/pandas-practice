"""
102_rolling_sharpe_sortino_ratio.py
Topic: Computing Rolling Sharpe and Sortino Ratios for Risk-Adjusted Returns
"""

import pandas as pd
import numpy as np

dates = pd.date_range("2026-01-01", periods=15, freq="B")
rng = np.random.default_rng(7)
returns = pd.Series(rng.normal(0.002, 0.015, len(dates)), index=dates, name="Daily_Return")

df = pd.DataFrame(returns)
risk_free_daily = 0.0002  # ~5% annual risk-free rate
excess = df["Daily_Return"] - risk_free_daily

# 1. 5-day rolling Sharpe Ratio (annualized by sqrt(252))
rolling_mean = excess.rolling(5).mean()
rolling_std = df["Daily_Return"].rolling(5).std()
df["Sharpe_5D"] = ((rolling_mean / rolling_std) * np.sqrt(252)).round(2)

# 2. 5-day rolling Sortino Ratio (downside deviation only)
downside = df["Daily_Return"].where(df["Daily_Return"] < 0, 0.0)
downside_std = downside.rolling(5).std()
df["Sortino_5D"] = ((rolling_mean / downside_std.replace(0, np.nan)) * np.sqrt(252)).round(2)

df["Daily_Return_Pct"] = (df["Daily_Return"] * 100).round(2)
print("Rolling Risk-Adjusted Return Metrics:\n", df[["Daily_Return_Pct", "Sharpe_5D", "Sortino_5D"]].tail(10))
