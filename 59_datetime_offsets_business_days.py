"""
59_datetime_offsets_business_days.py
Topic: Business Days, Custom Offsets, and Date Arithmetic with pd.offsets
"""

import pandas as pd
from pandas.tseries.offsets import BDay, MonthEnd

# 1. Generate a business-day schedule (excludes Saturdays & Sundays)
b_dates = pd.bdate_range(start="2026-12-21", periods=5)
schedule = pd.DataFrame({"Start_Date": b_dates})

# 2. Add 5 business days and snap to month-end using pd.offsets
schedule["Due_Plus_5_BDays"] = schedule["Start_Date"] + BDay(5)
schedule["Month_End"] = schedule["Start_Date"] + MonthEnd(0)

# 3. Calculate calendar days elapsed vs. business days added
schedule["Calendar_Span"] = (schedule["Due_Plus_5_BDays"] - schedule["Start_Date"]).dt.days

print("Business Day Project Schedule:\n", schedule)
