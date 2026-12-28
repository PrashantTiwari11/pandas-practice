"""
88_merge_validate_cardinality.py
Topic: Enforcing Join Integrity with pd.merge(validate=...) in Pandas
"""

import pandas as pd

# Unique customer dimension table (1 row per Customer_ID)
customers = pd.DataFrame({
    "Customer_ID": [101, 102, 103],
    "Name": ["Amit", "Priya", "Rohan"]
})

# Orders fact table (multiple orders per Customer_ID)
orders = pd.DataFrame({
    "Order_ID": [1, 2, 3, 4],
    "Customer_ID": [101, 101, 102, 103],
    "Amount": [1500, 2200, 3400, 1800]
})

# 1. Valid many_to_one merge succeeds cleanly
merged_ok = pd.merge(orders, customers, on="Customer_ID", how="left", validate="many_to_one")
print("Validated many_to_one Merge:\n", merged_ok)

# 2. Catch accidental duplicate keys before they silently explode row counts
bad_customers = pd.concat([customers, pd.DataFrame({"Customer_ID": [101], "Name": ["Amit Dup"]})], ignore_index=True)

try:
    pd.merge(orders, bad_customers, on="Customer_ID", how="left", validate="many_to_one")
except pd.errors.MergeError as err:
    print(f"\nCaught MergeError as expected: {err}")
