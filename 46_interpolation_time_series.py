"""
46_interpolation_time_series.py
Topic: Filling Missing Time-Series Readings with Linear, Time, and Polynomial Interpolation
"""

import pandas as pd
import numpy as np

# Irregularly spaced sensor/temperature readings with missing values
dates = pd.to_datetime([
    "2026-06-01 08:00",
    "2026-06-01 09:00",
    "2026-06-01 11:00",  # 2-hour gap
    "2026-06-01 12:00",
    "2026-06-01 15:00"   # 3-hour gap
])

df = pd.DataFrame({
    "Temperature_C": [28.0, np.nan, 34.0, np.nan, 38.0]
}, index=dates)

# 1. Standard linear interpolation (treats gaps as equally spaced)
df["Linear_Fill"] = df["Temperature_C"].interpolate(method="linear").round(2)

# 2. Time-aware interpolation (weights based on actual timestamp distance)
df["Time_Fill"] = df["Temperature_C"].interpolate(method="time").round(2)

# 3. Forward-fill followed by backward-fill (step interpolation)
df["Ffill_Bfill"] = df["Temperature_C"].ffill().bfill()

print("Interpolated Sensor Data:\n", df)
