"""
97_pareto_abc_analysis.py
Topic: Pareto (80/20 Rule) and ABC Inventory Classification in Pandas
"""

import pandas as pd

sales = pd.DataFrame({
    "SKU": ["SKU-A", "SKU-B", "SKU-C", "SKU-D", "SKU-E", "SKU-F", "SKU-G", "SKU-H"],
    "Annual_Revenue": [420000, 280000, 110000, 70000, 45000, 35000, 25000, 15000]
})

# 1. Sort descending by revenue
pareto = sales.sort_values("Annual_Revenue", ascending=False).reset_index(drop=True)

# 2. Compute percentage share and cumulative percentage share
total_rev = pareto["Annual_Revenue"].sum()
pareto["Share_Pct"] = (pareto["Annual_Revenue"] / total_rev * 100).round(2)
pareto["Cum_Share_Pct"] = pareto["Share_Pct"].cumsum().round(2)

# 3. Assign ABC classes: A (top 80%), B (next 15%), C (remaining 5%)
def assign_abc(cum_pct):
    if cum_pct <= 80:
        return "A"
    elif cum_pct <= 95:
        return "B"
    return "C"

pareto["ABC_Class"] = pareto["Cum_Share_Pct"].apply(assign_abc)

print("Pareto & ABC Classification:\n", pareto)
