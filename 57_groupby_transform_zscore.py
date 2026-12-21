"""
57_groupby_transform_zscore.py
Topic: Group-Wise Normalization and Z-Score Standardization using transform()
"""

import pandas as pd

# Student exam scores across different subjects (different difficulty scales)
scores = pd.DataFrame({
    "Subject": ["Math", "Math", "Math", "Math", "Physics", "Physics", "Physics", "Physics"],
    "Student": ["Amit", "Priya", "Rohan", "Sneha", "Amit", "Priya", "Rohan", "Sneha"],
    "Marks": [72, 85, 90, 65, 58, 74, 80, 62]
})

# 1. Group mean and standard deviation broadcast back to original row shape
group_mean = scores.groupby("Subject")["Marks"].transform("mean")
group_std = scores.groupby("Subject")["Marks"].transform("std")

scores["Subject_Avg"] = group_mean.round(2)
scores["Diff_From_Avg"] = (scores["Marks"] - group_mean).round(2)
scores["Z_Score"] = ((scores["Marks"] - group_mean) / group_std).round(2)

print("Normalized Exam Scores (with Z-Scores):\n", scores)
