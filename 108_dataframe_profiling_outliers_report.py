"""
108_dataframe_profiling_outliers_report.py
Topic: Numeric Distribution & IQR Outlier Profiling Report in Pandas
"""

import pandas as pd
import numpy as np

def outlier_report(df: pd.DataFrame) -> pd.DataFrame:
    num_df = df.select_dtypes(include="number")
    rows = []
    for col in num_df.columns:
        s = num_df[col].dropna()
        q1, q3 = s.quantile(0.25), s.quantile(0.75)
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        n_outliers = int(((s < low) | (s > high)).sum())
        rows.append({
            "Column": col,
            "Mean": round(s.mean(), 2),
            "Median": round(s.median(), 2),
            "Std": round(s.std(), 2),
            "Skew": round(s.skew(), 2),
            "IQR_Lower": round(low, 2),
            "IQR_Upper": round(high, 2),
            "Outlier_Count": n_outliers
        })
    return pd.DataFrame(rows)

sample = pd.DataFrame({
    "Revenue": [1200, 1350, 1400, 1280, 1500, 1320, 1450, 8900],
    "Latency_ms": [42, 48, 45, 50, 47, 52, 49, 260],
    "Rating": [4.2, 4.5, 4.1, 4.6, 4.3, 4.4, 4.5, 4.0]
})

print("Numeric Distribution & Outlier Report:\n", outlier_report(sample).to_string(index=False))
