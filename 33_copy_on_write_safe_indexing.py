"""
33_copy_on_write_safe_indexing.py
Topic: Copy-on-Write (CoW) and Safe Chained Indexing with .loc in Pandas
"""

import pandas as pd

# Enable Copy-on-Write explicitly (default behavior in modern Pandas 3.x)
pd.options.mode.copy_on_write = True

df = pd.DataFrame({
    "Product": ["Laptop", "Tablet", "Monitor", "Keyboard"],
    "Price": [60000, 25000, 15000, 2000],
    "Stock": [10, 25, 15, 50]
})

# 1. With Copy-on-Write, slicing creates a lazy copy without mutating the original
subset = df[df["Price"] > 20000]
subset["Stock"] = 0  # Safely updates 'subset' only; 'df' remains untouched

print("Original DataFrame (Unchanged):\n", df)
print("\nFiltered Subset (Updated Independently):\n", subset)

# 2. Recommended way to update values in-place on the original DataFrame: use .loc[]
df.loc[df["Price"] > 20000, "Discounted"] = True
df["Discounted"] = df["Discounted"].fillna(False)

print("\nUpdated Original DataFrame via .loc[]:\n", df)
