"""
35_vectorization_performance_tips.py
Topic: Benchmarking Loops vs. apply() vs. NumPy/Pandas Vectorization
"""

import pandas as pd
import numpy as np
import time

# Create a 100,000-row dataset
n = 100_000
rng = np.random.default_rng(42)
df = pd.DataFrame({
    "Price": rng.uniform(100, 5000, size=n),
    "Quantity": rng.integers(1, 20, size=n)
})

# 1. Slowest: Python loop with iterrows()
start = time.perf_counter()
totals_loop = [row["Price"] * row["Quantity"] for _, row in df.iterrows()]
t_loop = time.perf_counter() - start

# 2. Moderate: row-wise apply()
start = time.perf_counter()
totals_apply = df.apply(lambda r: r["Price"] * r["Quantity"], axis=1)
t_apply = time.perf_counter() - start

# 3. Fastest: Direct Pandas / NumPy vectorization
start = time.perf_counter()
totals_vec = df["Price"] * df["Quantity"]
t_vec = time.perf_counter() - start

print(f"iterrows() time:     {t_loop:.4f}s")
print(f"apply(axis=1) time:  {t_apply:.4f}s")
print(f"Vectorized time:     {t_vec:.6f}s")
print(f"Speedup vs iterrows: {t_loop / max(t_vec, 1e-9):.0f}x faster")
