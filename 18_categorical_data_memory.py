"""
18_categorical_data_memory.py
Topic: Categorical Data Type and Memory Optimization in Pandas
"""

import pandas as pd

# Simulated large dataset with repeated string categories
n = 10000
df = pd.DataFrame({
    "Customer_ID": range(1, n + 1),
    "City": ["Ahmedabad", "Mumbai", "Delhi", "Pune"] * (n // 4),
    "Membership_Tier": ["Silver", "Gold", "Platinum", "Silver"] * (n // 4)
})

# 1. Check memory usage before optimization
mem_before = df.memory_usage(deep=True).sum()
print(f"Memory usage before optimization: {mem_before:,} bytes")

# 2. Convert low-cardinality string columns to 'category' dtype
df["City"] = df["City"].astype("category")

# 3. Create an ordered categorical column for logical sorting
tier_order = pd.CategoricalDtype(categories=["Silver", "Gold", "Platinum"], ordered=True)
df["Membership_Tier"] = df["Membership_Tier"].astype(tier_order)

mem_after = df.memory_usage(deep=True).sum()
print(f"Memory usage after optimization:  {mem_after:,} bytes")
print(f"Memory saved: {((mem_before - mem_after) / mem_before) * 100:.1f}%")

# 4. Filter using ordered comparison
high_tiers = df[df["Membership_Tier"] > "Silver"]
print("\nSample High-Tier Customers:\n", high_tiers.head())
