"""
17_melt_wide_to_long.py
Topic: Reshaping DataFrames from Wide to Long Format using melt() in Pandas
"""

import pandas as pd

# Wide-format DataFrame (monthly sales across columns)
wide_df = pd.DataFrame({
    "Store": ["Store_A", "Store_B", "Store_C"],
    "Jan": [15000, 22000, 18000],
    "Feb": [17000, 21000, 19500],
    "Mar": [16500, 24000, 21000]
})

print("Wide Format DataFrame:\n", wide_df)

# 1. Unpivot columns into 'Month' and 'Sales' using melt()
long_df = pd.melt(
    wide_df,
    id_vars=["Store"],
    value_vars=["Jan", "Feb", "Mar"],
    var_name="Month",
    value_name="Sales"
)

print("\nLong Format DataFrame (Melted):\n", long_df)

# 2. Group melted data for clean analysis
store_totals = long_df.groupby("Store")["Sales"].sum().reset_index()
print("\nTotal Sales per Store:\n", store_totals)
