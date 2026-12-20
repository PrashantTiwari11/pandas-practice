"""
53_rfm_customer_segmentation.py
Topic: RFM (Recency, Frequency, Monetary) Customer Segmentation in Pandas
"""

import pandas as pd

# Simulated transaction log
txns = pd.DataFrame({
    "Customer_ID": [101, 101, 101, 102, 102, 103, 104, 104, 104, 104],
    "Txn_Date": pd.to_datetime([
        "2026-10-05", "2026-11-12", "2026-12-10",
        "2026-08-20", "2026-09-15",
        "2026-05-01",
        "2026-11-01", "2026-11-18", "2026-12-02", "2026-12-18"
    ]),
    "Amount": [2500, 3200, 4100, 1500, 1800, 900, 5000, 4200, 6100, 3800]
})

# Reference snapshot date (e.g., end of period)
snapshot_date = pd.Timestamp("2026-12-20")

# 1. Compute Recency (days since last purchase), Frequency, and Monetary value
rfm = txns.groupby("Customer_ID").agg(
    Recency=("Txn_Date", lambda d: (snapshot_date - d.max()).days),
    Frequency=("Txn_Date", "count"),
    Monetary=("Amount", "sum")
).reset_index()

# 2. Assign RFM tier labels based on total spend and recency
def label_segment(row):
    if row["Recency"] <= 30 and row["Frequency"] >= 3:
        return "Champions"
    elif row["Recency"] <= 100 and row["Frequency"] >= 2:
        return "Loyal"
    else:
        return "At Risk"

rfm["Segment"] = rfm.apply(label_segment, axis=1)

print("RFM Customer Segmentation:\n", rfm.sort_values("Monetary", ascending=False))
