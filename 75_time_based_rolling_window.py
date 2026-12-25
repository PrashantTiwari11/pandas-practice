"""
75_time_based_rolling_window.py
Topic: Time-Based Rolling Windows ('3D', '7D') on Irregular Timestamps in Pandas
"""

import pandas as pd

# Irregular transaction timestamps (missing days in between)
sales = pd.DataFrame({
    "Date": pd.to_datetime([
        "2026-12-01",
        "2026-12-02",
        "2026-12-04",  # Dec 3 missing
        "2026-12-07",  # Dec 5-6 missing
        "2026-12-08",
        "2026-12-10"
    ]),
    "Revenue": [1200, 1500, 1800, 2200, 1900, 2500]
}).set_index("Date")

# Unlike integer window=3 (which takes 3 rows regardless of gaps),
# '3D' and '7D' roll over exact calendar durations.
sales["Rolling_3D_Sum"] = sales["Revenue"].rolling("3D").sum()
sales["Rolling_7D_Avg"] = sales["Revenue"].rolling("7D").mean().round(2)
sales["Rolling_7D_Count"] = sales["Revenue"].rolling("7D").count().astype(int)

print("Time-Based Rolling Windows on Irregular Dates:\n", sales)
