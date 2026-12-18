"""
45_period_index_fiscal_years.py
Topic: Working with Time Spans using pd.Period, PeriodIndex, and Fiscal Quarters in Pandas
"""

import pandas as pd

# 1. Create a PeriodIndex representing Indian fiscal quarters (April–March cycle: Q-MAR)
fiscal_quarters = pd.period_range(start="2025Q1", periods=6, freq="Q-MAR")

df = pd.DataFrame({
    "Fiscal_Quarter": fiscal_quarters,
    "Revenue_Lakhs": [42.5, 48.0, 55.2, 61.8, 51.0, 58.4],
    "Expenses_Lakhs": [30.0, 32.5, 36.0, 39.2, 34.0, 37.5]
})

df["Profit_Lakhs"] = (df["Revenue_Lakhs"] - df["Expenses_Lakhs"]).round(2)

# 2. Extract exact start and end dates for each period
df["Start_Date"] = df["Fiscal_Quarter"].dt.start_time.dt.date
df["End_Date"] = df["Fiscal_Quarter"].dt.end_time.dt.date

print("Fiscal Quarter Performance (Q-MAR):\n", df)

# 3. Convert periods to annual frequency summary
annual_summary = df.groupby(df["Fiscal_Quarter"].dt.year)["Revenue_Lakhs"].sum()
print("\nTotal Revenue by Fiscal Year:\n", annual_summary)
