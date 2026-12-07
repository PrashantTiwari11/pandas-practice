"""
13_read_write_csv_excel_json.py
Topic: Reading and Writing CSV, JSON, and Excel Files in Pandas
"""

import pandas as pd
import os

# Sample DataFrame
data = {
    "Product_ID": [101, 102, 103, 104],
    "Product_Name": ["Wireless Mouse", "Mechanical Keyboard", "USB-C Hub", "Webcam"],
    "Price": [799, 2499, 1299, 1999],
    "In_Stock": [True, True, False, True]
}

df = pd.DataFrame(data)

# 1. Export to CSV (without row index)
df.to_csv("products.csv", index=False)
df_from_csv = pd.read_csv("products.csv")
print("Read from CSV:\n", df_from_csv)

# 2. Export to JSON (records orientation)
df.to_json("products.json", orient="records", indent=4)
df_from_json = pd.read_json("products.json")
print("\nRead from JSON:\n", df_from_json)

# 3. Clean up temporary sample files
for temp_file in ["products.csv", "products.json"]:
    if os.path.exists(temp_file):
        os.remove(temp_file)
