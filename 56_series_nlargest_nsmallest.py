"""
56_series_nlargest_nsmallest.py
Topic: Fast Top-N / Bottom-N Queries with nlargest(), nsmallest(), and value_counts()
"""

import pandas as pd

products = pd.DataFrame({
    "Product": ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard", "Mouse", "Headset", "Webcam"],
    "Category": ["Tech", "Tech", "Tech", "Tech", "Accessory", "Accessory", "Accessory", "Accessory"],
    "Revenue": [450000, 620000, 180000, 210000, 45000, 32000, 95000, 58000],
    "Units_Sold": [9, 20, 6, 14, 18, 40, 19, 16]
})

# 1. Top 3 products by Revenue (faster than sort_values().head(3))
top3_revenue = products.nlargest(3, "Revenue")
print("Top 3 Products by Revenue:\n", top3_revenue[["Product", "Revenue"]])

# 2. Bottom 3 products by Units Sold
bottom3_units = products.nsmallest(3, "Units_Sold")
print("\nBottom 3 Products by Units Sold:\n", bottom3_units[["Product", "Units_Sold"]])

# 3. Top 2 products within each Category using groupby() + apply()
top2_per_cat = (
    products.sort_values("Revenue", ascending=False)
    .groupby("Category", as_index=False)
    .head(2)
)
print("\nTop 2 Products per Category:\n", top2_per_cat[["Category", "Product", "Revenue"]])
