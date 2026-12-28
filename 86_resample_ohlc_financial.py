"""
86_resample_ohlc_financial.py
Topic: Financial Candlestick Aggregation (OHLC) with resample().ohlc() in Pandas
"""

import pandas as pd

# Simulated intraday tick prices
timestamps = pd.date_range("2026-12-28 09:15", periods=12, freq="15min")
ticks = pd.DataFrame({
    "Price": [1500, 1508, 1495, 1512, 1510, 1522, 1518, 1525, 1530, 1520, 1535, 1528],
    "Volume": [120, 150, 180, 200, 110, 240, 160, 190, 210, 140, 300, 170]
}, index=timestamps)

# Resample 15-min ticks into hourly OHLC (Open, High, Low, Close) bars + total Volume
ohlc = ticks["Price"].resample("1h").ohlc()
ohlc["Volume"] = ticks["Volume"].resample("1h").sum()

print("Hourly OHLC Candlestick Summary:\n", ohlc)
