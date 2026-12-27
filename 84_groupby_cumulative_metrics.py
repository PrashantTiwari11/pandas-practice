"""
84_groupby_cumulative_metrics.py
Topic: Group-Wise Cumulative Sums, Running Totals, and Expanding Percentages
"""

import pandas as pd

ledger = pd.DataFrame({
    "Department": ["IT", "IT", "IT", "Marketing", "Marketing", "Marketing"],
    "Month": ["Oct", "Nov", "Dec", "Oct", "Nov", "Dec"],
    "Spend": [120000, 135000, 150000, 80000, 95000, 110000]
})

# 1. Running cumulative spend within each department
ledger["Cum_Spend"] = ledger.groupby("Department")["Spend"].cumsum()

# 2. Running percentage of the department's total quarterly spend
dept_total = ledger.groupby("Department")["Spend"].transform("sum")
ledger["Cum_Pct_Of_Total"] = ((ledger["Cum_Spend"] / dept_total) * 100).round(1)

# 3. Running maximum spend so far within each department
ledger["Running_Max"] = ledger.groupby("Department")["Spend"].cummax()

print("Department Cumulative Budget Tracking:\n", ledger)
