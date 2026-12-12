"""
27_sqlite_database_io.py
Topic: Reading from and Writing to SQL Databases (SQLite) with Pandas
"""

import pandas as pd
import sqlite3

# Create an in-memory SQLite database connection
conn = sqlite3.connect(":memory:")

employees_df = pd.DataFrame({
    "Emp_ID": [1, 2, 3, 4],
    "Name": ["Amit", "Priya", "Rohan", "Sneha"],
    "Department": ["Engineering", "Design", "Engineering", "Analytics"],
    "Salary": [85000, 72000, 92000, 78000]
})

# 1. Write DataFrame to a SQL table using to_sql()
employees_df.to_sql("employees", conn, if_exists="replace", index=False)

# 2. Query data using a parameterized SQL query via read_sql_query()
query = """
SELECT Department,
       COUNT(*) AS Headcount,
       AVG(Salary) AS Avg_Salary
FROM employees
WHERE Salary >= ?
GROUP BY Department
ORDER BY Avg_Salary DESC
"""

dept_report = pd.read_sql_query(query, conn, params=(75000,))
print("SQL Query Result:\n", dept_report)

conn.close()
