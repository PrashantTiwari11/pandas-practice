"""
09_merge_join_dataframes.py
Topic: Merging and Joining DataFrames (inner, left, right, outer) in Pandas
"""

import pandas as pd

# Employees table
employees = pd.DataFrame({
    "Emp_ID": [101, 102, 103, 104],
    "Name": ["Amit", "Priya", "Rahul", "Sneha"],
    "Dept_ID": ["D1", "D2", "D1", "D4"]
})

# Departments table
departments = pd.DataFrame({
    "Dept_ID": ["D1", "D2", "D3"],
    "Dept_Name": ["Engineering", "Marketing", "Finance"]
})

print("Employees:\n", employees)
print("\nDepartments:\n", departments)

# 1. Inner Join (only matching Dept_IDs in both tables)
inner_merged = pd.merge(employees, departments, on="Dept_ID", how="inner")
print("\nInner Merge:\n", inner_merged)

# 2. Left Join (all employees, matching departments)
left_merged = pd.merge(employees, departments, on="Dept_ID", how="left")
print("\nLeft Merge:\n", left_merged)

# 3. Outer Join (all records from both tables)
outer_merged = pd.merge(employees, departments, on="Dept_ID", how="outer")
print("\nOuter Merge:\n", outer_merged)
