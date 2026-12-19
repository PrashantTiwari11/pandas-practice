"""
51_timezone_localization_conversion.py
Topic: Timezone Localization, Conversion, and Daylight Saving Handling in Pandas
"""

import pandas as pd

# Naive timestamps logged in UTC
df = pd.DataFrame({
    "Event": ["Server Start", "Peak Traffic", "Daily Backup", "Report Sent"],
    "Timestamp_UTC": pd.to_datetime([
        "2026-06-15 03:30:00",
        "2026-06-15 10:00:00",
        "2026-06-15 18:30:00",
        "2026-06-15 22:15:00"
    ])
})

# 1. Localize naive timestamps to UTC
df["Timestamp_UTC"] = df["Timestamp_UTC"].dt.tz_localize("UTC")

# 2. Convert to IST (Asia/Kolkata) and US Eastern (America/New_York)
df["Timestamp_IST"] = df["Timestamp_UTC"].dt.tz_convert("Asia/Kolkata")
df["Timestamp_EST"] = df["Timestamp_UTC"].dt.tz_convert("America/New_York")

print("Multi-Timezone Event Log:\n", df)

# 3. Extract local hour in IST for business-hour filtering
df["Hour_IST"] = df["Timestamp_IST"].dt.hour
business_hours = df[(df["Hour_IST"] >= 9) & (df["Hour_IST"] <= 18)]
print("\nEvents During IST Business Hours (9 AM - 6 PM):\n", business_hours[["Event", "Timestamp_IST"]])
