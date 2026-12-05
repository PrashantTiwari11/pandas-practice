"""
05_handle_missing_data.py
Topic: Handling Missing Data (NaN / None) in Pandas
"""

import pandas as pd
import numpy as np

# Sample DataFrame with missing values
data = {
    "Employee": ["Amit", "Priya", "Rahul", "Sneha", "Vikram"],
    "Department": ["IT", "HR", np.nan, "Finance", "IT"],
    "Salary": [60000, np.nan, 55000, 70000, np.nan],
    "Experience": [3, 5, 2, np.nan, 4]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# 1. Detect missing values
print("\nMissing values per column:\n", df.isnull().sum())

# 2. Drop rows where any value is missing
df_dropped = df.dropna()
print("\nAfter dropna():\n", df_dropped)

# 3. Fill missing values with specific defaults or statistics
df_filled = df.copy()
df_filled["Department"] = df_filled["Department"].fillna("General")
df_filled["Salary"] = df_filled["Salary"].fillna(df_filled["Salary"].mean())
df_filled["Experience"] = df_filled["Experience"].fillna(df_filled["Experience"].median())

print("\nAfter fillna():\n", df_filled)
