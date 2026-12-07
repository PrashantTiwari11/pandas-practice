"""
14_duplicates_outliers_cleaning.py
Topic: Detecting & Removing Duplicates and Handling Outliers in Pandas
"""

import pandas as pd

data = {
    "Customer_ID": [1, 2, 2, 3, 4, 5],
    "Name": ["Rohan", "Neha", "Neha", "Amit", "Priya", "Vikram"],
    "Purchase_Amount": [1200, 1500, 1500, 1350, 1400, 25000]  # 25000 is an outlier
}

df = pd.DataFrame(data)
print("Raw Data:\n", df)

# 1. Detect and remove duplicate rows
print("\nDuplicate rows count:", df.duplicated().sum())
df_no_dups = df.drop_duplicates(keep="first").reset_index(drop=True)
print("\nAfter Removing Duplicates:\n", df_no_dups)

# 2. Detect and filter outliers using the IQR (Interquartile Range) method
Q1 = df_no_dups["Purchase_Amount"].quantile(0.25)
Q3 = df_no_dups["Purchase_Amount"].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df_clean = df_no_dups[
    (df_no_dups["Purchase_Amount"] >= lower_bound) &
    (df_no_dups["Purchase_Amount"] <= upper_bound)
]
print("\nAfter Removing Outliers (IQR Method):\n", df_clean)
