"""
48_multi_table_pipeline_capstone.py
Topic: Multi-Table Relational Analytics Capstone (Customers + Orders + Products)
"""

import pandas as pd

# 1. Normalized relational tables
customers = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 4],
    "Name": ["Amit", "Priya", "Rohan", "Sneha"],
    "Segment": ["Retail", "Corporate", "Retail", "Corporate"]
})

products = pd.DataFrame({
    "Product_ID": ["P1", "P2", "P3"],
    "Product_Name": ["Laptop", "Monitor", "Keyboard"],
    "Unit_Price": [55000, 14000, 2500]
})

orders = pd.DataFrame({
    "Order_ID": [101, 102, 103, 104, 105],
    "Customer_ID": [1, 2, 2, 3, 4],
    "Product_ID": ["P1", "P2", "P3", "P2", "P1"],
    "Qty": [1, 3, 5, 1, 2]
})

# 2. Join all three tables and compute line-item totals
sales_fact = (
    orders
    .merge(customers, on="Customer_ID", how="left")
    .merge(products, on="Product_ID", how="left")
    .assign(Line_Total=lambda d: d["Unit_Price"] * d["Qty"])
)

print("Unified Sales Fact Table:\n", sales_fact)

# 3. Executive summary by Customer Segment
segment_kpi = (
    sales_fact
    .groupby("Segment")
    .agg(
        Orders=("Order_ID", "count"),
        Units_Sold=("Qty", "sum"),
        Total_Revenue=("Line_Total", "sum")
    )
    .sort_values(by="Total_Revenue", ascending=False)
    .reset_index()
)

print("\nSegment KPI Summary:\n", segment_kpi)
