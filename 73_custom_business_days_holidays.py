"""
73_custom_business_days_holidays.py
Topic: Custom Business Day Schedules Excluding Holidays with CustomBusinessDay
"""

import pandas as pd
from pandas.tseries.offsets import CustomBusinessDay

# Define Indian national/bank holidays for late 2026
holidays = [
    "2026-10-02",  # Gandhi Jayanti
    "2026-12-25",  # Christmas
]

# Create a custom business day offset (Mon-Fri, excluding specified holidays)
cbday = CustomBusinessDay(holidays=holidays)

# Generate a 10-business-day schedule around Christmas 2026
work_dates = pd.date_range(start="2026-12-22", periods=6, freq=cbday)
df = pd.DataFrame({
    "Work_Date": work_dates,
    "Day_Name": work_dates.day_name()
})
df["Next_Work_Date"] = df["Work_Date"] + cbday

print("Custom Business Day Schedule (Excluding Holidays):\n", df)
