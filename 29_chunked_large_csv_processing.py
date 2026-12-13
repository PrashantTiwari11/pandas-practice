"""
29_chunked_large_csv_processing.py
Topic: Processing Large CSV Datasets in Chunks using chunksize in Pandas
"""

import pandas as pd
import os

# 1. Create a sample dataset simulating a larger CSV log file
sample_rows = 200
raw_df = pd.DataFrame({
    "Transaction_ID": range(1, sample_rows + 1),
    "Category": ["Electronics", "Groceries", "Clothing", "Books"] * (sample_rows // 4),
    "Amount": [2500, 450, 1200, 350] * (sample_rows // 4)
})

csv_path = "large_transactions_sample.csv"
raw_df.to_csv(csv_path, index=False)

# 2. Read and aggregate in chunks of 50 rows to keep memory footprint low
chunk_totals = {}
chunk_count = 0

for chunk in pd.read_csv(csv_path, chunksize=50):
    chunk_count += 1
    grouped = chunk.groupby("Category")["Amount"].sum()
    for category, total in grouped.items():
        chunk_totals[category] = chunk_totals.get(category, 0) + total

summary_df = pd.DataFrame(
    list(chunk_totals.items()),
    columns=["Category", "Total_Revenue"]
).sort_values(by="Total_Revenue", ascending=False).reset_index(drop=True)

print(f"Processed {sample_rows} rows across {chunk_count} chunks.")
print("\nAggregated Revenue by Category:\n", summary_df)

# Clean up temporary file
if os.path.exists(csv_path):
    os.remove(csv_path)
