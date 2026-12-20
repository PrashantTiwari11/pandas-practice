"""
54_dataframe_compare_diff.py
Topic: Comparing Two DataFrame Versions Cell-by-Cell with DataFrame.compare()
"""

import pandas as pd

# Yesterday's snapshot of product inventory
prev_df = pd.DataFrame({
    "SKU": ["A1", "A2", "A3", "A4"],
    "Price": [1200, 2500, 800, 3500],
    "Stock": [50, 30, 100, 20],
    "Status": ["Active", "Active", "Active", "Active"]
}).set_index("SKU")

# Today's updated snapshot
curr_df = pd.DataFrame({
    "SKU": ["A1", "A2", "A3", "A4"],
    "Price": [1200, 2750, 800, 3200],     # A2 & A4 prices changed
    "Stock": [45, 30, 0, 20],            # A1 & A3 stock changed
    "Status": ["Active", "Active", "Out of Stock", "Active"]
}).set_index("SKU")

# 1. Show only the differences (self = prev_df, other = curr_df)
diff_table = prev_df.compare(curr_df, result_names=("Previous", "Current"))
print("Cell-by-Cell Audit Diff:\n", diff_table)

# 2. Row-aligned diff keeping index for easy reporting
diff_rows = prev_df.compare(curr_df, align_axis=0, result_names=("Previous", "Current"))
print("\nRow-Aligned Diff View:\n", diff_rows)
