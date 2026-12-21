"""
60_memory_downcasting_pipeline.py
Topic: Reducing DataFrame Memory Footprint with Numeric Downcasting & Categories
"""

import pandas as pd
import numpy as np

n = 50_000
rng = np.random.default_rng(42)

raw_df = pd.DataFrame({
    "ID": np.arange(1, n + 1, dtype="int64"),
    "Age": rng.integers(18, 65, size=n, dtype="int64"),
    "Rating": rng.uniform(1.0, 5.0, size=n).astype("float64"),
    "City": rng.choice(["Rajkot", "Surat", "Ahmedabad", "Mumbai"], size=n)
})

mem_before = raw_df.memory_usage(deep=True).sum()

# Downcast numeric columns and convert repeated strings to category
opt_df = raw_df.copy()
opt_df["ID"] = pd.to_numeric(opt_df["ID"], downcast="unsigned")
opt_df["Age"] = pd.to_numeric(opt_df["Age"], downcast="unsigned")
opt_df["Rating"] = pd.to_numeric(opt_df["Rating"], downcast="float")
opt_df["City"] = opt_df["City"].astype("category")

mem_after = opt_df.memory_usage(deep=True).sum()

print(f"Memory before: {mem_before / 1024:.1f} KB")
print(f"Memory after:  {mem_after / 1024:.1f} KB")
print(f"Memory saved:  {((mem_before - mem_after) / mem_before) * 100:.1f}%")
print("\nOptimized Dtypes:\n", opt_df.dtypes)
