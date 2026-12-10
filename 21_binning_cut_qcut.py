"""
21_binning_cut_qcut.py
Topic: Discretizing and Binning Continuous Data with pd.cut() and pd.qcut()
"""

import pandas as pd

data = {
    "Candidate": ["Aarav", "Diya", "Rohan", "Sneha", "Kabir", "Meera", "Vikram", "Anjali"],
    "Score": [42, 58, 64, 71, 78, 85, 91, 97]
}

df = pd.DataFrame(data)

# 1. Fixed-width binning with pd.cut()
bins = [0, 50, 70, 85, 100]
labels = ["Fail", "Average", "Good", "Distinction"]
df["Grade"] = pd.cut(df["Score"], bins=bins, labels=labels)

# 2. Equal-frequency (quantile) binning with pd.qcut()
df["Quartile"] = pd.qcut(df["Score"], q=4, labels=["Q1 (Bottom)", "Q2", "Q3", "Q4 (Top)"])

print("Binned Candidate Scores:\n", df)
print("\nGrade Distribution:\n", df["Grade"].value_counts())
