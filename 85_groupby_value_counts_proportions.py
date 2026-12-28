"""
85_groupby_value_counts_proportions.py
Topic: Group-Wise Frequency Counts and Proportions with groupby().value_counts()
"""

import pandas as pd

orders = pd.DataFrame({
    "City": ["Rajkot", "Rajkot", "Rajkot", "Rajkot", "Surat", "Surat", "Surat", "Ahmedabad", "Ahmedabad"],
    "Payment_Mode": ["UPI", "UPI", "Card", "COD", "UPI", "Card", "Card", "UPI", "UPI"]
})

# 1. Raw counts per City and Payment_Mode
counts = orders.groupby("City")["Payment_Mode"].value_counts()
print("Payment Mode Counts per City:\n", counts)

# 2. Normalized proportions (% share within each City)
proportions = (
    orders.groupby("City")["Payment_Mode"]
    .value_counts(normalize=True)
    .mul(100)
    .round(1)
    .unstack(fill_value=0)
)
print("\nPayment Mode Share (% per City):\n", proportions)
