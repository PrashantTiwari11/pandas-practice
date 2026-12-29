"""
92_dataframe_align_arithmetic.py
Topic: Safe Arithmetic Across Mismatched Indexes using align() and fill_value
"""

import pandas as pd

q1_sales = pd.DataFrame({
    "North": [120, 150],
    "West": [200, 180]
}, index=["Laptops", "Monitors"])

q2_sales = pd.DataFrame({
    "West": [220, 195],
    "South": [140, 160]
}, index=["Monitors", "Tablets"])

# 1. Align both DataFrames to the union of rows and columns
q1_aligned, q2_aligned = q1_sales.align(q2_sales, join="outer", fill_value=0)
print("Aligned Q1 Sales:\n", q1_aligned)
print("\nAligned Q2 Sales:\n", q2_aligned)

# 2. Direct safe addition using .add(..., fill_value=0)
h1_total = q1_sales.add(q2_sales, fill_value=0).astype(int)
print("\nCombined H1 Sales (No NaNs):\n", h1_total)
