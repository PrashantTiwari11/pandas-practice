"""
16_multiindex_stack_unstack.py
Topic: Hierarchical Indexing (MultiIndex), Stack, and Unstack in Pandas
"""

import pandas as pd

data = {
    "City": ["Mumbai", "Mumbai", "Delhi", "Delhi", "Bangalore", "Bangalore"],
    "Quarter": ["Q1", "Q2", "Q1", "Q2", "Q1", "Q2"],
    "Revenue": [500, 620, 450, 510, 580, 690],
    "Profit": [120, 150, 100, 130, 145, 180]
}

df = pd.DataFrame(data)

# 1. Set a MultiIndex (City, Quarter)
multi_df = df.set_index(["City", "Quarter"])
print("MultiIndex DataFrame:\n", multi_df)

# 2. Select data from a specific outer index level
print("\nMumbai Data:\n", multi_df.loc["Mumbai"])

# 3. Unstack inner index level (Quarter) into columns
unstacked_df = multi_df["Revenue"].unstack()
print("\nUnstacked Revenue by Quarter:\n", unstacked_df)

# 4. Stack columns back into a MultiIndex Series
restacked = unstacked_df.stack()
print("\nRestacked Series:\n", restacked)
