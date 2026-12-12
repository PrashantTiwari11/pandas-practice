"""
25_conditional_np_where_select.py
Topic: Vectorized Conditional Logic with np.where(), np.select(), and mask() in Pandas
"""

import pandas as pd
import numpy as np

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005],
    "Customer_Type": ["Regular", "VIP", "Regular", "VIP", "New"],
    "Order_Value": [1200, 8500, 4200, 15000, 900]
}

df = pd.DataFrame(data)

# 1. Binary condition using np.where()
df["Shipping"] = np.where(df["Order_Value"] >= 3000, "Free", "Paid")

# 2. Multi-condition tier assignment using np.select()
conditions = [
    (df["Customer_Type"] == "VIP") & (df["Order_Value"] >= 10000),
    (df["Customer_Type"] == "VIP") | (df["Order_Value"] >= 4000),
    (df["Order_Value"] >= 1000)
]
choices = ["20% Discount", "10% Discount", "5% Discount"]

df["Offer"] = np.select(conditions, choices, default="No Discount")

# 3. Masking values conditionally with Series.where()
df["Adjusted_Value"] = df["Order_Value"].where(df["Order_Value"] >= 1000, other=1000)

print("Conditional Logic Output:\n", df)
