"""
12_string_datetime_operations.py
Topic: String Operations (.str) and DateTime Handling (pd.to_datetime) in Pandas
"""

import pandas as pd

data = {
    "Order_ID": ["ord-101", "ord-102", "ord-103", "ord-104"],
    "Customer_Email": ["amit@gmail.com", "priya@yahoo.com", "rahul@gmail.com", "sneha@outlook.com"],
    "Order_Date": ["2026-01-15", "2026-02-20", "2026-03-05", "2026-03-28"]
}

df = pd.DataFrame(data)

# 1. String operations using .str accessor
df["Order_ID"] = df["Order_ID"].str.upper()
df["Domain"] = df["Customer_Email"].str.split("@").str[1]
df["Is_Gmail"] = df["Customer_Email"].str.contains("gmail")

# 2. DateTime conversion and feature extraction
df["Order_Date"] = pd.to_datetime(df["Order_Date"])
df["Year"] = df["Order_Date"].dt.year
df["Month_Name"] = df["Order_Date"].dt.month_name()
df["Day_of_Week"] = df["Order_Date"].dt.day_name()

print("Processed DataFrame:\n", df)
