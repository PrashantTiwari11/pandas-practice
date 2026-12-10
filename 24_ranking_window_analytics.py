"""
24_ranking_window_analytics.py
Topic: Ranking, Cumulative Extremes, and Group-Wise Window Analytics in Pandas
"""

import pandas as pd

sales_df = pd.DataFrame({
    "Region": ["West", "West", "West", "North", "North", "North"],
    "Salesperson": ["Amit", "Priya", "Karan", "Neha", "Rohan", "Simran"],
    "Revenue": [85000, 92000, 92000, 78000, 88000, 69000]
})

# 1. Overall dense ranking
sales_df["Overall_Rank"] = sales_df["Revenue"].rank(ascending=False, method="dense").astype(int)

# 2. Group-wise ranking within each Region
sales_df["Region_Rank"] = (
    sales_df.groupby("Region")["Revenue"]
    .rank(ascending=False, method="min")
    .astype(int)
)

# 3. Percentage contribution to regional total using transform()
region_totals = sales_df.groupby("Region")["Revenue"].transform("sum")
sales_df["Region_Share_Pct"] = ((sales_df["Revenue"] / region_totals) * 100).round(2)

print("Ranked Sales Performance:\n", sales_df.sort_values(["Region", "Region_Rank"]))
