"""
42_interval_index_ranges.py
Topic: Range-Based Lookups and Binning with pd.IntervalIndex in Pandas
"""

import pandas as pd

# 1. Define non-overlapping tax/commission brackets as an IntervalIndex
brackets = pd.IntervalIndex.from_breaks(
    [0, 10000, 50000, 100000, 500000],
    closed="right"
)

commission_rates = pd.Series([0.02, 0.05, 0.08, 0.12], index=brackets, name="Commission_Rate")
print("Commission Brackets:\n", commission_rates)

# 2. Look up commission rates for specific sales amounts
sales_amounts = [8500, 32000, 75000, 220000]
sales_df = pd.DataFrame({"Salesperson": ["Amit", "Priya", "Rohan", "Sneha"], "Sales": sales_amounts})

# Map each sale to its matching Interval and rate
sales_df["Bracket"] = pd.cut(sales_df["Sales"], bins=brackets)
sales_df["Rate"] = sales_df["Sales"].map(commission_rates)
sales_df["Commission"] = (sales_df["Sales"] * sales_df["Rate"]).round(2)

print("\nSales Commission Report:\n", sales_df)
