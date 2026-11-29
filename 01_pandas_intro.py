# Day 1 - Pandas Introduction
# Install pandas first: pip install pandas

import pandas as pd

print("Pandas version:", pd.__version__)

# Create a Series (one-dimensional data)
marks = pd.Series([85, 90, 78, 92, 88])
print("\nMarks Series:")
print(marks)

# Create a DataFrame (two-dimensional tabular data)
data = {
    "Name": ["Aman", "Riya", "Karan", "Neha"],
    "Age": [21, 20, 22, 19],
    "Marks": [85, 90, 78, 92],
}

df = pd.DataFrame(data)
print("\nDataFrame:")
print(df)
