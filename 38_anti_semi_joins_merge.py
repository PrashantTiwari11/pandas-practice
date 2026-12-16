"""
38_anti_semi_joins_merge.py
Topic: Left-Anti Joins and Semi-Joins using pd.merge(indicator=True) in Pandas
"""

import pandas as pd

all_students = pd.DataFrame({
    "Roll_No": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Priya", "Rohan", "Sneha", "Vikram"]
})

submitted_assignments = pd.DataFrame({
    "Roll_No": [101, 103, 105],
    "Submitted_On": ["2026-03-10", "2026-03-11", "2026-03-12"]
})

# 1. Left-Anti Join: Find students who have NOT submitted their assignment
merged = pd.merge(
    all_students,
    submitted_assignments[["Roll_No"]],
    on="Roll_No",
    how="left",
    indicator=True
)

pending_students = merged[merged["_merge"] == "left_only"].drop(columns=["_merge"])
print("Left-Anti Join (Pending Submissions):\n", pending_students)

# 2. Semi-Join: Keep rows from left table that have a match in right table (no duplicate columns)
submitted_students = all_students[all_students["Roll_No"].isin(submitted_assignments["Roll_No"])]
print("\nSemi-Join (Submitted Students):\n", submitted_students)
