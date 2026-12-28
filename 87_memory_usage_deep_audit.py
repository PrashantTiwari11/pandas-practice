"""
87_memory_usage_deep_audit.py
Topic: Auditing Column-Level Memory Usage and Object Overhead in Pandas
"""

import pandas as pd

df = pd.DataFrame({
    "ID": range(1, 5001),
    "Amount": [199.99] * 5000,
    "Status": ["Completed"] * 5000,
    "Notes": ["Standard order processed via online gateway"] * 5000
})

# Shallow vs. deep memory usage (deep=True measures actual string object bytes)
mem_audit = pd.DataFrame({
    "Dtype": df.dtypes,
    "Shallow_Bytes": df.memory_usage(index=False, deep=False),
    "Deep_Bytes": df.memory_usage(index=False, deep=True)
})
mem_audit["Deep_KB"] = (mem_audit["Deep_Bytes"] / 1024).round(2)

print("Column-Level Memory Audit:\n", mem_audit)
print(f"\nTotal Deep Memory: {mem_audit['Deep_KB'].sum():.2f} KB")
