"""
89_rolling_zscore_anomaly_detection.py
Topic: Detecting Time-Series Anomalies with Rolling Z-Scores in Pandas
"""

import pandas as pd

dates = pd.date_range("2026-12-01", periods=12, freq="D")
traffic = pd.DataFrame({
    "Requests": [1020, 980, 1050, 995, 1010, 1030, 1850, 1005, 990, 1015, 1040, 2100]
}, index=dates)

# 5-day rolling baseline mean and standard deviation
window = 5
traffic["Rolling_Mean"] = traffic["Requests"].rolling(window).mean().round(1)
traffic["Rolling_Std"] = traffic["Requests"].rolling(window).std().round(1)

# Rolling Z-score: how many standard deviations above/below the rolling mean
traffic["Z_Score"] = (
    (traffic["Requests"] - traffic["Rolling_Mean"]) / traffic["Rolling_Std"]
).round(2)

# Flag anomalies where |Z-Score| > 1.5
traffic["Is_Anomaly"] = traffic["Z_Score"].abs() > 1.5

print("Traffic Anomaly Detection (Rolling Z-Score):\n", traffic)
