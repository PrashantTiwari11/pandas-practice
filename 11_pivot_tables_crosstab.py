"""
11_pivot_tables_crosstab.py
Topic: Creating Pivot Tables and Cross-Tabulations in Pandas
"""

import pandas as pd

data = {
    "Region": ["North", "North", "South", "South", "East", "East"],
    "Category": ["Electronics", "Clothing", "Electronics", "Clothing", "Electronics", "Clothing"],
    "Sales": [50000, 20000, 65000, 25000, 40000, 18000],
    "Units": [50, 100, 60, 120, 45, 90]
}

df = pd.DataFrame(data)
print("Sales Data:\n", df)

# 1. Pivot Table summarizing Sales by Region and Category
pivot_sales = pd.pivot_table(
    df,
    values="Sales",
    index="Region",
    columns="Category",
    aggfunc="sum",
    margins=True,
    margins_name="Total"
)
print("\nPivot Table (Total Sales):\n", pivot_sales)

# 2. Cross-tabulation for frequency counts
crosstab_counts = pd.crosstab(df["Region"], df["Category"])
print("\nCrosstab Frequency:\n", crosstab_counts)
