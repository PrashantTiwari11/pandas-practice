"""
39_parquet_feather_binary_io.py
Topic: Fast Columnar Storage with Parquet and Feather Formats in Pandas
"""

import pandas as pd
import os

df = pd.DataFrame({
    "Transaction_ID": range(1, 6),
    "Customer": ["Amit", "Priya", "Rohan", "Sneha", "Vikram"],
    "Amount": [1250.50, 3400.00, 890.75, 5120.00, 2310.25],
    "Timestamp": pd.date_range("2026-01-01", periods=5, freq="h")
})

parquet_file = "transactions_sample.parquet"

try:
    # 1. Write DataFrame to Apache Parquet (preserves exact dtypes & compresses well)
    df.to_parquet(parquet_file, index=False)

    # 2. Read back only selected columns (column pruning)
    loaded_df = pd.read_parquet(parquet_file, columns=["Transaction_ID", "Customer", "Amount"])
    print("Loaded from Parquet (Selected Columns):\n", loaded_df)
    print("\nPreserved Dtypes:\n", loaded_df.dtypes)
except ImportError as e:
    print("Install 'pyarrow' or 'fastparquet' to run Parquet I/O:", e)
finally:
    if os.path.exists(parquet_file):
        os.remove(parquet_file)
