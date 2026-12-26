"""
78_assign_multiple_dependent_cols.py
Topic: Chaining Dependent Column Calculations Inside a Single assign() Call
"""

import pandas as pd

orders = pd.DataFrame({
    "Product": ["Laptop", "Monitor", "Keyboard", "Mouse"],
    "Price": [55000, 15000, 2500, 800],
    "Qty": [2, 3, 5, 10]
})

# Each lambda inside assign() sees columns created by earlier arguments in the same call
invoice = orders.assign(
    Subtotal=lambda d: d["Price"] * d["Qty"],
    Discount=lambda d: d["Subtotal"].where(d["Subtotal"] < 50000, d["Subtotal"] * 0.10).where(d["Subtotal"] >= 50000, 0),
    Taxable_Amount=lambda d: d["Subtotal"] - d["Discount"],
    GST_18=lambda d: (d["Taxable_Amount"] * 0.18).round(2),
    Final_Total=lambda d: (d["Taxable_Amount"] + d["GST_18"]).round(2)
)

print("Invoice with Chained Dependent Columns:\n", invoice)
