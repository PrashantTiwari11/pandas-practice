"""
37_pd_col_declarative_expressions.py
Topic: Declarative Column Expressions with pd.col() (and Fallback Compatibility) in Pandas
"""

import pandas as pd

df = pd.DataFrame({
    "Product": ["Laptop", "Mouse", "Monitor", "Keyboard", "Headset"],
    "Price": [60000, 800, 18000, 2500, 3200],
    "Quantity": [3, 15, 5, 10, 8]
})

# Pandas 3.0+ introduced pd.col() for concise declarative column references
# without writing repetitive lambda functions inside assign() or loc[].
if hasattr(pd, "col"):
    result = df.assign(
        Gross_Total=pd.col("Price") * pd.col("Quantity"),
        After_Discount=(pd.col("Price") * pd.col("Quantity")) * 0.90
    )
    filtered = result.loc[pd.col("Gross_Total") > 15000]
else:
    result = df.assign(
        Gross_Total=lambda d: d["Price"] * d["Quantity"],
        After_Discount=lambda d: (d["Price"] * d["Quantity"]) * 0.90
    )
    filtered = result.loc[lambda d: d["Gross_Total"] > 15000]

print("Calculated Sales DataFrame:\n", result)
print("\nHigh-Value Orders (Gross_Total > 15000):\n", filtered)
