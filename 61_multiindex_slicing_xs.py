"""
61_multiindex_slicing_xs.py
Topic: Advanced MultiIndex Slicing with pd.IndexSlice and xs() in Pandas
"""

import pandas as pd

arrays = [
    ["West", "West", "West", "West", "North", "North", "North", "North"],
    ["2025", "2025", "2026", "2026", "2025", "2025", "2026", "2026"],
    ["Q1", "Q2", "Q1", "Q2", "Q1", "Q2", "Q1", "Q2"]
]
index = pd.MultiIndex.from_arrays(arrays, names=["Region", "Year", "Quarter"])

df = pd.DataFrame({
    "Revenue": [120, 145, 160, 180, 95, 110, 130, 150],
    "Profit": [25, 32, 38, 44, 18, 22, 29, 35]
}, index=index).sort_index()

# 1. Use pd.IndexSlice to slice across multiple index levels
idx = pd.IndexSlice
q1_data = df.loc[idx[:, :, "Q1"], :]
print("All Regions - Q1 Data (IndexSlice):\n", q1_data)

# 2. Cross-section extraction using xs()
data_2026 = df.xs("2026", level="Year")
print("\nYear 2026 Cross-Section (xs):\n", data_2026)
