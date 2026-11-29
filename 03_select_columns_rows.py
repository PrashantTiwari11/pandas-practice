# Day 1 - Select columns and rows
import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Karan", "Neha", "Dev"],
    "Age": [21, 20, 22, 19, 21],
    "Marks": [85, 90, 67, 92, 74],
    "City": ["Rajkot", "Gonda", "Ahmedabad", "Rajkot", "Delhi"],
}

df = pd.DataFrame(data)

# Select one column
print("Names:")
print(df["Name"])

# Select multiple columns
print("\nName and Marks:")
print(df[["Name", "Marks"]])

# Select rows by position
print("\nFirst two rows:")
print(df.iloc[0:2])

# Select rows using a condition
print("\nStudents scoring above 80:")
print(df[df["Marks"] > 80])

# Select rows and columns using loc
print("\nRows 0 and 2, Name and Marks:")
print(df.loc[[0, 2], ["Name", "Marks"]])
