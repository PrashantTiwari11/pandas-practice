"""
41_sparse_arrays_memory.py
Topic: Sparse Arrays and Memory-Efficient DataFrames (SparseDtype) in Pandas
"""

import pandas as pd
import numpy as np

# Create a mostly-zero matrix (e.g., user-item interaction or clickstream log)
rng = np.random.default_rng(42)
rows, cols = 1000, 20
data = rng.choice([0, 0, 0, 0, 0, 0, 0, 0, 0, 1], size=(rows, cols))

dense_df = pd.DataFrame(data, columns=[f"Item_{i}" for i in range(1, cols + 1)])

# Convert to SparseDtype (only stores non-zero values and their positions)
sparse_df = dense_df.astype(pd.SparseDtype("int64", fill_value=0))

dense_mem = dense_df.memory_usage(deep=True).sum()
sparse_mem = sparse_df.memory_usage(deep=True).sum()

print(f"Dense DataFrame memory:  {dense_mem:,} bytes")
print(f"Sparse DataFrame memory: {sparse_mem:,} bytes")
print(f"Memory saved:            {((dense_mem - sparse_mem) / dense_mem) * 100:.1f}%")
print(f"Sparse density:          {sparse_df.sparse.density:.2%}")

# Standard aggregations still work seamlessly
print("\nTop 5 most-interacted items:")
print(sparse_df.sum().sort_values(ascending=False).head(5))
