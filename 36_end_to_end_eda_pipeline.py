"""
36_end_to_end_eda_pipeline.py
Topic: Complete Exploratory Data Analysis (EDA) Summary Pipeline in Pandas
"""

import pandas as pd
import numpy as np

# Simulated e-commerce dataset with realistic messiness
raw_orders = pd.DataFrame({
    "Order_ID": [101, 102, 103, 103, 104, 105, 106],
    "Customer": ["  amit ", "PRIYA", "rohan", "rohan", "Sneha", None, "Vikram"],
    "Category": ["Electronics", "Clothing", "Electronics", "Electronics", "Home", "Clothing", "Electronics"],
    "Amount": [45000, 2500, 18000, 18000, np.nan, 3200, 52000],
    "Order_Date": ["2026-01-05", "2026-01-12", "2026-02-03", "2026-02-03", "2026-02-18", "2026-03-01", "2026-03-14"]
})

def run_eda_audit(df):
    return pd.DataFrame({
        "Dtype": df.dtypes,
        "Non_Null": df.notnull().sum(),
        "Missing": df.isnull().sum(),
        "Unique": df.nunique()
    })

print("=== 1. INITIAL DATA AUDIT ===")
print(run_eda_audit(raw_orders))

# Clean and transform pipeline
clean_orders = (
    raw_orders
    .drop_duplicates(subset=["Order_ID"])
    .assign(
        Customer=lambda d: d["Customer"].fillna("Guest").str.strip().str.title(),
        Amount=lambda d: d["Amount"].fillna(d["Amount"].median()),
        Order_Date=lambda d: pd.to_datetime(d["Order_Date"]),
        Month=lambda d: pd.to_datetime(d["Order_Date"]).dt.month_name()
    )
    .reset_index(drop=True)
)

print("\n=== 2. CLEANED DATASET ===")
print(clean_orders)

# Category-level KPI summary
kpi_summary = clean_orders.groupby("Category").agg(
    Orders=("Order_ID", "count"),
    Total_Revenue=("Amount", "sum"),
    Avg_Order_Value=("Amount", "mean")
).round(2).reset_index()

print("\n=== 3. CATEGORY KPI SUMMARY ===")
print(kpi_summary)
