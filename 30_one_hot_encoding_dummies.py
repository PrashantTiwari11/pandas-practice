"""
30_one_hot_encoding_dummies.py
Topic: One-Hot Encoding and Feature Preparation with pd.get_dummies() and factorize()
"""

import pandas as pd

customers = pd.DataFrame({
    "Customer_ID": [101, 102, 103, 104, 105],
    "City": ["Rajkot", "Ahmedabad", "Surat", "Rajkot", "Vadodara"],
    "Plan": ["Basic", "Pro", "Enterprise", "Pro", "Basic"],
    "Monthly_Spend": [499, 1499, 3999, 1499, 499]
})

print("Original DataFrame:\n", customers)

# 1. Integer label encoding using pd.factorize()
customers["Plan_Code"], unique_plans = pd.factorize(customers["Plan"])
print("\nPlan Mapping:", dict(enumerate(unique_plans)))

# 2. One-hot encoding categorical columns with pd.get_dummies()
encoded_df = pd.get_dummies(
    customers,
    columns=["City", "Plan"],
    drop_first=False,
    dtype=int
)

print("\nOne-Hot Encoded DataFrame:\n", encoded_df)
