"""
82_pivot_table_multiple_aggfuncs.py
Topic: Pivot Tables with Multiple Aggregations & Flattened Columns in Pandas
"""

import pandas as pd

sales = pd.DataFrame({
    "Region": ["West", "West", "West", "North", "North", "North"],
    "Channel": ["Online", "Retail", "Online", "Online", "Retail", "Retail"],
    "Revenue": [45000, 30000, 55000, 40000, 25000, 35000],
    "Units": [10, 8, 12, 9, 6, 11]
})

# Apply different aggregation functions per value column
pt = pd.pivot_table(
    sales,
    index="Region",
    columns="Channel",
    values=["Revenue", "Units"],
    aggfunc={"Revenue": ["sum", "mean"], "Units": "sum"},
    fill_value=0
)

# Flatten MultiIndex column headers into clean single-level strings
pt.columns = ["_".join(col).strip() for col in pt.columns.to_flat_index()]
pt = pt.reset_index()

print("Flattened Multi-Agg Pivot Table:\n", pt)
