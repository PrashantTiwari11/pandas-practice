"""
08_apply_map_functions.py
Topic: Custom Transformations with apply(), map(), and replace()
"""

import pandas as pd

data = {
    "Student": ["Aarav", "Diya", "Kabir", "Meera"],
    "Marks": [88, 42, 73, 95],
    "Grade_Code": ["A", "D", "B", "A"]
}

df = pd.DataFrame(data)
print("Original DataFrame:\n", df)

# 1. Use apply() on a Series with a custom function
def categorize_result(marks):
    return "Pass" if marks >= 50 else "Fail"

df["Result"] = df["Marks"].apply(categorize_result)

# 2. Use apply() across rows (axis=1)
df["Summary"] = df.apply(
    lambda row: f"{row['Student']} scored {row['Marks']} ({row['Result']})",
    axis=1
)

# 3. Use map() to translate values using a dictionary
grade_descriptions = {
    "A": "Excellent",
    "B": "Good",
    "C": "Average",
    "D": "Needs Improvement"
}
df["Remarks"] = df["Grade_Code"].map(grade_descriptions)

print("\nTransformed DataFrame:\n", df)
