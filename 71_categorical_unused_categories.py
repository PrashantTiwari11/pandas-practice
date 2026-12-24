"""
71_categorical_unused_categories.py
Topic: Managing Categorical Levels (add, rename, reorder, remove_unused_categories)
"""

import pandas as pd

df = pd.DataFrame({
    "Ticket_ID": [101, 102, 103, 104, 105],
    "Priority": pd.Categorical(
        ["Low", "High", "Medium", "High", "Low"],
        categories=["Low", "Medium", "High", "Critical"],
        ordered=True
    )
})

print("Original Categories:", list(df["Priority"].cat.categories))
print("\nValue Counts (includes unused 'Critical'):\n", df["Priority"].value_counts(sort=False))

# 1. Remove unused categories after filtering or cleanup
df["Priority"] = df["Priority"].cat.remove_unused_categories()
print("\nAfter remove_unused_categories():", list(df["Priority"].cat.categories))

# 2. Rename categories cleanly
df["Priority"] = df["Priority"].cat.rename_categories({"Low": "P3", "Medium": "P2", "High": "P1"})

# 3. Reorder categories logically (highest priority first)
df["Priority"] = df["Priority"].cat.reorder_categories(["P1", "P2", "P3"], ordered=True)

print("\nSorted by Reordered Priority:\n", df.sort_values("Priority"))
