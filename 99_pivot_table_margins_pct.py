"""
99_pivot_table_margins_pct.py
Topic: Revenue Pivot Table with Grand Totals and Percentage Contribution in Pandas
"""

import pandas as pd

orders = pd.DataFrame({
    "Region": ["West", "West", "North", "North", "South", "South"],
    "Quarter": ["Q1", "Q2", "Q1", "Q2", "Q1", "Q2"],
    "Revenue": [180000, 220000, 150000, 170000, 120000, 160000]
})

# 1. Pivot table with row and column totals (margins=True)
pt = pd.pivot_table(
    orders,
    values="Revenue",
    index="Region",
    columns="Quarter",
    aggfunc="sum",
    margins=True,
    margins_name="Total"
)

# 2. Convert every cell into percentage of the Grand Total
grand_total = pt.loc["Total", "Total"]
pt_pct = (pt / grand_total * 100).round(1)

print("Revenue Pivot Table (INR):\n", pt)
print("\nPercentage of Grand Total (%):\n", pt_pct)
