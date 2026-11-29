# Day 1 - Create and inspect a DataFrame
import pandas as pd

students = {
    "Name": ["Aman", "Riya", "Karan", "Neha", "Dev"],
    "City": ["Rajkot", "Gonda", "Ahmedabad", "Rajkot", "Delhi"],
    "Marks": [85, 90, 67, 92, 74],
    "Passed": [True, True, True, True, True],
}

df = pd.DataFrame(students)

print("Full DataFrame:")
print(df)

print("\nFirst 3 rows:")
print(df.head(3))

print("\nLast 2 rows:")
print(df.tail(2))

print("\nShape (rows, columns):")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nData types:")
print(df.dtypes)
