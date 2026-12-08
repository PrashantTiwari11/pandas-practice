"""
19_query_eval_expressions.py
Topic: Fast Filtering and Column Arithmetic with query() and eval() in Pandas
"""

import pandas as pd

data = {
    "Product": ["Laptop", "Tablet", "Phone", "Headphones", "Smartwatch"],
    "Category": ["Electronics", "Electronics", "Electronics", "Accessories", "Accessories"],
    "Price": [65000, 30000, 45000, 3500, 12000],
    "Units_Sold": [15, 25, 40, 80, 35],
    "Discount_Rate": [0.10, 0.05, 0.08, 0.15, 0.12]
}

df = pd.DataFrame(data)

# 1. Clean SQL-like filtering with query()
min_price = 20000
premium_electronics = df.query("Category == 'Electronics' and Price >= @min_price")
print("Filtered with query():\n", premium_electronics)

# 2. Compute new columns cleanly with eval()
df.eval(
    """
    Gross_Revenue = Price * Units_Sold
    Net_Revenue = Gross_Revenue * (1 - Discount_Rate)
    """,
    inplace=True
)

print("\nDataFrame after eval():\n", df[["Product", "Gross_Revenue", "Net_Revenue"]])
