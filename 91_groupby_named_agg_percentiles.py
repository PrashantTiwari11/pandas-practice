"""
91_groupby_named_agg_percentiles.py
Topic: Computing Custom Percentiles (P50, P90) with Named Aggregations
"""

import pandas as pd

latencies = pd.DataFrame({
    "Endpoint": ["/login"] * 6 + ["/checkout"] * 6,
    "Latency_ms": [45, 52, 48, 60, 110, 55, 180, 210, 195, 320, 450, 205]
})

def p90(series):
    return series.quantile(0.90)

sla_report = latencies.groupby("Endpoint").agg(
    Requests=("Latency_ms", "count"),
    Avg_ms=("Latency_ms", "mean"),
    P50_ms=("Latency_ms", "median"),
    P90_ms=("Latency_ms", p90),
    Max_ms=("Latency_ms", "max")
).round(1).reset_index()

print("API Endpoint SLA Percentile Report:\n", sla_report)
