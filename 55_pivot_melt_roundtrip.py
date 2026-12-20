"""
55_pivot_melt_roundtrip.py
Topic: Pivoting Long Data to Wide with pivot() and Reversing with melt()
"""

import pandas as pd

# Normalized (long) monthly metrics table
long_df = pd.DataFrame({
    "Month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"],
    "Channel": ["Online", "Store", "Online", "Store", "Online", "Store"],
    "Revenue": [120000, 85000, 135000, 90000, 150000, 95000]
})

print("Original Long Format:\n", long_df)

# 1. Reshape long -> wide using pivot()
wide_df = long_df.pivot(index="Month", columns="Channel", values="Revenue")
wide_df["Total"] = wide_df.sum(axis=1)
print("\nPivoted Wide Format:\n", wide_df)

# 2. Round-trip back from wide -> long using melt()
roundtrip_long = (
    wide_df.drop(columns=["Total"])
    .reset_index()
    .melt(id_vars="Month", var_name="Channel", value_name="Revenue")
)
print("\nRound-Tripped Back to Long Format:\n", roundtrip_long)
