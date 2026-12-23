"""
67_merge_ordered_time_series.py
Topic: Combining Ordered Time-Series Data with Forward Fill using pd.merge_ordered()
"""

import pandas as pd

# Stock price updates (irregular timestamps)
prices = pd.DataFrame({
    "Date": pd.to_datetime(["2026-01-01", "2026-01-03", "2026-01-06"]),
    "Stock_Price": [1500, 1525, 1510]
})

# Macro index updates (different dates)
index_data = pd.DataFrame({
    "Date": pd.to_datetime(["2026-01-01", "2026-01-02", "2026-01-04", "2026-01-06"]),
    "Market_Index": [24000, 24120, 24080, 24250]
})

# Outer-join while preserving time order and forward-filling missing values
aligned_df = pd.merge_ordered(
    prices,
    index_data,
    on="Date",
    fill_method="ffill"
)

print("Ordered & Forward-Filled Time Series:\n", aligned_df)
