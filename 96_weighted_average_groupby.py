"""
96_weighted_average_groupby.py
Topic: Computing Group-Wise Weighted Averages in Pandas
"""

import pandas as pd
import numpy as np

portfolio = pd.DataFrame({
    "Sector": ["IT", "IT", "IT", "Banking", "Banking", "Energy", "Energy"],
    "Stock": ["TCS", "INFY", "WIPRO", "HDFC", "ICICI", "RELIANCE", "NTPC"],
    "Return_Pct": [12.5, 10.0, 6.0, 9.5, 11.0, 14.0, 8.0],
    "Weight": [0.50, 0.30, 0.20, 0.60, 0.40, 0.70, 0.30]
})

# Multiply value by weight first, then divide summed products by summed weights
portfolio["Weighted_Return"] = portfolio["Return_Pct"] * portfolio["Weight"]

sector_summary = (
    portfolio.groupby("Sector")
    .agg(
        Total_Weight=("Weight", "sum"),
        Simple_Avg_Return=("Return_Pct", "mean"),
        Weighted_Sum=("Weighted_Return", "sum")
    )
    .assign(Weighted_Avg_Return=lambda d: (d["Weighted_Sum"] / d["Total_Weight"]).round(2))
    .drop(columns=["Weighted_Sum"])
    .round(2)
    .reset_index()
)

print("Sector Simple vs. Weighted Average Return (%):\n", sector_summary)
