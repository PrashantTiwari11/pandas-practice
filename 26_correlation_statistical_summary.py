"""
26_correlation_statistical_summary.py
Topic: Descriptive Statistics, Correlation Matrices, and Covariance in Pandas
"""

import pandas as pd

data = {
    "Ad_Spend": [10, 15, 20, 25, 30, 35, 40],
    "Website_Visits": [1200, 1750, 2300, 2900, 3400, 4100, 4600],
    "Conversions": [45, 68, 85, 110, 130, 155, 180],
    "Bounce_Rate": [55.0, 52.5, 49.0, 46.5, 44.0, 41.0, 38.5]
}

df = pd.DataFrame(data)

# 1. Extended summary statistics (including custom percentiles)
summary = df.describe(percentiles=[0.10, 0.50, 0.90]).round(2)
print("Summary Statistics:\n", summary)

# 2. Pearson correlation matrix
corr_matrix = df.corr(method="pearson").round(3)
print("\nPearson Correlation Matrix:\n", corr_matrix)

# 3. Pairwise correlation with a target column
target_corr = corr_matrix["Conversions"].sort_values(ascending=False)
print("\nCorrelation with Conversions:\n", target_corr)
