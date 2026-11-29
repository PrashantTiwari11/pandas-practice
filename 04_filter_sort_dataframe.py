# Day 1 - Filter and sort DataFrames
import pandas as pd

data = {
    "Name": ["Aman", "Riya", "Karan", "Neha", "Dev"],
    "Marks": [85, 90, 67, 92, 74],
    "City": ["Rajkot", "Gonda", "Ahmedabad", "Rajkot", "Delhi"],
}

df = pd.DataFrame(data)

# Filter marks above or equal to 80
high_scores = df[df["Marks"] >= 80]
print("Marks >= 80:")
print(high_scores)

# Filter students from Rajkot
rajkot_students = df[df["City"] == "Rajkot"]
print("\nStudents from Rajkot:")
print(rajkot_students)

# Sort by marks (highest first)
sorted_df = df.sort_values(by="Marks", ascending=False)
print("\nSorted by Marks (descending):")
print(sorted_df)

# Sort by name alphabetically
print("\nSorted by Name:")
print(df.sort_values(by="Name"))
