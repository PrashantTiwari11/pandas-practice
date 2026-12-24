"""
70_groupby_filter_having.py
Topic: SQL HAVING-Style Group Filtering with groupby().filter() in Pandas
"""

import pandas as pd

sales = pd.DataFrame({
    "Store": ["Store_A", "Store_A", "Store_A", "Store_B", "Store_B", "Store_C", "Store_C", "Store_C"],
    "Month": ["Jan", "Feb", "Mar", "Jan", "Feb", "Jan", "Feb", "Mar"],
    "Revenue": [45000, 52000, 48000, 18000, 22000, 60000, 58000, 62000]
})

# Keep all rows only for stores whose average monthly revenue >= 40,000
high_perf_stores = sales.groupby("Store").filter(lambda g: g["Revenue"].mean() >= 40000)

# Keep stores that have all 3 months of reported data
complete_stores = sales.groupby("Store").filter(lambda g: len(g) == 3)

print("Stores with Avg Revenue >= 40,000 (SQL HAVING):\n", high_perf_stores)
print("\nStores with Complete 3-Month Data:\n", complete_stores)
