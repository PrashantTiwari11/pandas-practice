"""
10_concat_append_dataframes.py
Topic: Concatenating DataFrames Vertically and Horizontally in Pandas
"""

import pandas as pd

# Monthly sales data for Q1 and Q2
q1_sales = pd.DataFrame({
    "Month": ["Jan", "Feb", "Mar"],
    "Revenue": [120000, 135000, 150000]
})

q2_sales = pd.DataFrame({
    "Month": ["Apr", "May", "Jun"],
    "Revenue": [145000, 160000, 175000]
})

# 1. Vertical concatenation (stacking rows)
half_year_sales = pd.concat([q1_sales, q2_sales], ignore_index=True)
print("Vertical Concatenation (H1 Sales):\n", half_year_sales)

# 2. Concatenating with hierarchical keys
labeled_sales = pd.concat([q1_sales, q2_sales], keys=["Q1", "Q2"])
print("\nConcatenation with Keys:\n", labeled_sales)

# 3. Horizontal concatenation (adding columns side-by-side)
expenses = pd.DataFrame({
    "Expenses": [80000, 85000, 90000, 88000, 92000, 95000]
})

financials = pd.concat([half_year_sales, expenses], axis=1)
financials["Profit"] = financials["Revenue"] - financials["Expenses"]
print("\nHorizontal Concatenation (Revenue & Expenses):\n", financials)
