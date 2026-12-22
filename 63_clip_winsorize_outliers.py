"""
63_clip_winsorize_outliers.py
Topic: Capping Extreme Values (Winsorizing) with Series.clip() and quantile()
"""

import pandas as pd

df = pd.DataFrame({
    "Order_ID": range(1, 11),
    "Delivery_Mins": [22, 25, 28, 30, 32, 35, 38, 40, 120, 185]  # Extreme delays
})

# Calculate 10th and 90th percentile bounds
lower_cap = df["Delivery_Mins"].quantile(0.10)
upper_cap = df["Delivery_Mins"].quantile(0.90)

# Winsorize (cap outliers instead of dropping rows)
df["Capped_Mins"] = df["Delivery_Mins"].clip(lower=lower_cap, upper=upper_cap).round(1)

print(f"Lower Cap (10th pct): {lower_cap:.1f} mins | Upper Cap (90th pct): {upper_cap:.1f} mins")
print("\nOriginal vs. Capped Delivery Times:\n", df)
print(f"\nMean before capping: {df['Delivery_Mins'].mean():.1f} mins")
print(f"Mean after capping:  {df['Capped_Mins'].mean():.1f} mins")
