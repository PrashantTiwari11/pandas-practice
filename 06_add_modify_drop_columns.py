"""
06_add_modify_drop_columns.py
Topic: Adding, Modifying, and Dropping Columns & Rows in Pandas
"""

import pandas as pd

data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor"],
    "Price": [50000, 800, 1500, 12000],
    "Quantity": [2, 10, 5, 3]
}

df = pd.DataFrame(data)
print("Initial DataFrame:\n", df)

# 1. Add a new calculated column
df["Total_Sales"] = df["Price"] * df["Quantity"]

# 2. Add a column using assign()
df = df.assign(Discounted_Price=lambda x: x["Price"] * 0.90)

# 3. Modify existing column values
df["Price"] = df["Price"] + 100  # Price hike

# 4. Rename columns
df = df.rename(columns={"Quantity": "Units_Sold"})

# 5. Drop a column and a row
df_cleaned = df.drop(columns=["Discounted_Price"])
df_cleaned = df_cleaned.drop(index=1)  # Drop row with index 1 (Mouse)

print("\nModified DataFrame:\n", df_cleaned)
