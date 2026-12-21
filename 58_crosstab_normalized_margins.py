"""
58_crosstab_normalized_margins.py
Topic: Normalized Cross-Tabulations (Row/Column Percentages) with pd.crosstab()
"""

import pandas as pd

survey = pd.DataFrame({
    "Department": ["IT", "IT", "IT", "IT", "HR", "HR", "HR", "Sales", "Sales", "Sales"],
    "Work_Mode": ["Remote", "Remote", "Hybrid", "Office", "Hybrid", "Hybrid", "Office", "Office", "Office", "Hybrid"]
})

# 1. Raw counts with row and column totals
raw_ct = pd.crosstab(survey["Department"], survey["Work_Mode"], margins=True, margins_name="Total")
print("Raw Frequency Table:\n", raw_ct)

# 2. Row-normalized percentages (distribution within each Department)
row_pct = (
    pd.crosstab(survey["Department"], survey["Work_Mode"], normalize="index")
    .mul(100)
    .round(1)
)
print("\nRow-Normalized Percentages (% within Department):\n", row_pct)
