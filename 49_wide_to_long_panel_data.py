"""
49_wide_to_long_panel_data.py
Topic: Reshaping Multi-Metric Panel Data from Wide to Long using pd.wide_to_long()
"""

import pandas as pd

# Survey dataset tracking two metrics (Sales and Visits) across 2024, 2025, 2026
wide_panel = pd.DataFrame({
    "Store_ID": [101, 102, 103],
    "City": ["Rajkot", "Surat", "Ahmedabad"],
    "Sales_2024": [120, 150, 200],
    "Sales_2025": [135, 165, 220],
    "Sales_2026": [155, 180, 245],
    "Visits_2024": [1200, 1450, 2100],
    "Visits_2025": [1380, 1600, 2250],
    "Visits_2026": [1520, 1790, 2490]
})

print("Wide Panel Data:\n", wide_panel)

# Convert multiple stubnames simultaneously into tidy long format
long_panel = pd.wide_to_long(
    wide_panel,
    stubnames=["Sales", "Visits"],
    i=["Store_ID", "City"],
    j="Year",
    sep="_"
).reset_index()

long_panel["Avg_Sale_Per_Visit"] = (long_panel["Sales"] * 1000 / long_panel["Visits"]).round(2)

print("\nLong Panel Data (Tidy Format):\n", long_panel.sort_values(["Store_ID", "Year"]))
