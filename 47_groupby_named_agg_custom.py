"""
47_groupby_named_agg_custom.py
Topic: Custom Aggregation Functions and Named Aggregations with groupby().agg() in Pandas
"""

import pandas as pd

orders = pd.DataFrame({
    "City": ["Rajkot", "Rajkot", "Rajkot", "Ahmedabad", "Ahmedabad", "Surat", "Surat"],
    "Category": ["Electronics", "Clothing", "Electronics", "Electronics", "Home", "Clothing", "Electronics"],
    "Order_Value": [4500, 1200, 8900, 12000, 3400, 1800, 6700],
    "Discount": [200, 100, 500, 800, 150, 120, 400]
})

# Custom callable aggregation: spread (max - min)
def value_spread(series):
    return series.max() - series.min()

# Named aggregations produce clean, flat column names immediately
city_summary = orders.groupby("City").agg(
    Total_Orders=("Order_Value", "count"),
    Total_Revenue=("Order_Value", "sum"),
    Avg_Order=("Order_Value", "mean"),
    Order_Spread=("Order_Value", value_spread),
    Unique_Categories=("Category", "nunique"),
    Total_Discount=("Discount", "sum")
).round(2).reset_index()

print("City-Level Performance Summary:\n", city_summary)
