"""
65_eval_memory_efficient_math.py
Topic: High-Performance Arithmetic and Multi-Column Assignments using pd.eval()
"""

import pandas as pd
import numpy as np

# Generate 100,000 rows of financial transaction metrics
n = 100_000
rng = np.random.default_rng(42)
df = pd.DataFrame({
    "Units": rng.integers(1, 50, size=n),
    "Unit_Price": rng.uniform(100, 2000, size=n).round(2),
    "Tax_Rate": rng.choice([0.05, 0.12, 0.18], size=n),
    "Discount": rng.uniform(0, 50, size=n).round(2)
})

# Compute multiple columns in a single pass with reduced intermediate memory
df.eval(
    """
    Subtotal = Units * Unit_Price
    Tax_Amount = Subtotal * Tax_Rate
    Final_Total = Subtotal + Tax_Amount - Discount
    """,
    inplace=True
)

# Use pd.eval() directly for cross-DataFrame or boolean expressions
high_value_mask = pd.eval("df.Final_Total > 50000")
print(f"Total rows processed: {len(df):,}")
print(f"High-value orders (> 50,000): {high_value_mask.sum():,}")
print("\nSample Calculated Rows:\n", df[["Units", "Unit_Price", "Subtotal", "Final_Total"]].head())
