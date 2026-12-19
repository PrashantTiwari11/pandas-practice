"""
52_cohort_retention_matrix.py
Topic: Customer Cohort Analysis and Monthly Retention Matrix in Pandas
"""

import pandas as pd

# Simulated subscription/purchase events
txns = pd.DataFrame({
    "Customer_ID": [1, 1, 1, 2, 2, 3, 3, 4, 5, 5],
    "Txn_Date": pd.to_datetime([
        "2026-01-05", "2026-02-10", "2026-03-12",  # Customer 1: Jan, Feb, Mar
        "2026-01-18", "2026-02-22",                # Customer 2: Jan, Feb
        "2026-01-25", "2026-03-04",                # Customer 3: Jan, Mar
        "2026-02-08",                              # Customer 4: Feb only
        "2026-02-14", "2026-03-19"                 # Customer 5: Feb, Mar
    ])
})

# 1. Assign transaction month and each customer's first purchase month (Cohort)
txns["Txn_Month"] = txns["Txn_Date"].dt.to_period("M")
txns["Cohort_Month"] = txns.groupby("Customer_ID")["Txn_Month"].transform("min")

# 2. Calculate cohort age in months
txns["Cohort_Index"] = (txns["Txn_Month"] - txns["Cohort_Month"]).apply(lambda x: x.n)

# 3. Build cohort count table
cohort_counts = (
    txns.groupby(["Cohort_Month", "Cohort_Index"])["Customer_ID"]
    .nunique()
    .unstack(fill_value=0)
)

# 4. Convert counts to retention percentage relative to Month 0
cohort_sizes = cohort_counts.iloc[:, 0]
retention_pct = cohort_counts.divide(cohort_sizes, axis=0).mul(100).round(1)

print("Cohort Customer Counts:\n", cohort_counts)
print("\nCohort Retention Rate (%):\n", retention_pct)
