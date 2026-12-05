"""
07_groupby_aggregations.py
Topic: Grouping Data and Performing Aggregations in Pandas
"""

import pandas as pd

data = {
    "Department": ["Sales", "Sales", "IT", "IT", "HR", "HR"],
    "Employee": ["Rohan", "Neha", "Karan", "Simran", "Anjali", "Dev"],
    "Salary": [45000, 52000, 75000, 80000, 40000, 42000],
    "Bonus": [5000, 6000, 8000, 9000, 3000, 3500]
}

df = pd.DataFrame(data)
print("Employee Data:\n", df)

# 1. Group by Department and calculate mean salary
avg_salary = df.groupby("Department")["Salary"].mean()
print("\nAverage Salary by Department:\n", avg_salary)

# 2. Multiple aggregations using agg()
dept_summary = df.groupby("Department").agg(
    Total_Salary=("Salary", "sum"),
    Max_Salary=("Salary", "max"),
    Avg_Bonus=("Bonus", "mean"),
    Headcount=("Employee", "count")
).reset_index()

print("\nDepartment Summary:\n", dept_summary)
