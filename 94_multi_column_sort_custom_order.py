"""
94_multi_column_sort_custom_order.py
Topic: Sorting DataFrames by Custom Order and Multiple Columns Using Categorical
"""

import pandas as pd

tickets = pd.DataFrame({
    "Ticket_ID": [201, 202, 203, 204, 205, 206],
    "Severity": ["Low", "Critical", "Medium", "High", "Critical", "Low"],
    "Age_Hours": [48, 2, 12, 8, 5, 24]
})

# Define custom business-logic sort order
severity_order = pd.CategoricalDtype(
    categories=["Critical", "High", "Medium", "Low"],
    ordered=True
)
tickets["Severity"] = tickets["Severity"].astype(severity_order)

# Sort by Severity (Critical first), then oldest Age_Hours first
prioritized = tickets.sort_values(
    by=["Severity", "Age_Hours"],
    ascending=[True, False]
).reset_index(drop=True)

print("Prioritized Support Queue:\n", prioritized)
