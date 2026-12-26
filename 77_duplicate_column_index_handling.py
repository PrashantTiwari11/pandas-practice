"""
77_duplicate_column_index_handling.py
Topic: Detecting, Inspecting, and Resolving Duplicate Indexes and Columns in Pandas
"""

import pandas as pd

# 1. DataFrame with duplicate index labels
df_dup_idx = pd.DataFrame({
    "Score": [82, 90, 75, 88]
}, index=["Amit", "Priya", "Amit", "Rohan"])

print("Has duplicate index?", df_dup_idx.index.has_duplicates)
print("Duplicate index labels:", df_dup_idx.index[df_dup_idx.index.duplicated()].tolist())

# Aggregate duplicates on the index level
dedup_idx = df_dup_idx.groupby(level=0)["Score"].mean()
print("\nAggregated by Unique Index:\n", dedup_idx)

# 2. DataFrame with duplicate column names
df_dup_cols = pd.DataFrame(
    [[10, 20, 30], [40, 50, 60]],
    columns=["Price", "Tax", "Price"]
)
print("\nOriginal duplicate columns:", df_dup_cols.columns.tolist())

# Keep only the first occurrence of each column name
df_clean_cols = df_dup_cols.loc[:, ~df_dup_cols.columns.duplicated(keep="first")]
print("After keeping first unique column:\n", df_clean_cols)
