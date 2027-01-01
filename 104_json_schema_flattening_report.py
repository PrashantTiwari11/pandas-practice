"""
104_json_schema_flattening_report.py
Topic: Flattening Deeply Nested API Records with record_path and meta in json_normalize()
"""

import pandas as pd

api_payload = [
    {
        "Department": "Engineering",
        "Manager": "Amit",
        "Projects": [
            {"Name": "Online Exam Portal", "Budget": 150000, "Status": "Done"},
            {"Name": "API Gateway", "Budget": 220000, "Status": "Active"}
        ]
    },
    {
        "Department": "Product",
        "Manager": "Priya",
        "Projects": [
            {"Name": "LockerShare App", "Budget": 120000, "Status": "Active"}
        ]
    }
]

# Directly flatten nested list ('Projects') while retaining parent metadata columns
projects_df = pd.json_normalize(
    api_payload,
    record_path="Projects",
    meta=["Department", "Manager"]
)

print("Flattened Project Portfolio:\n", projects_df)

# Department budget roll-up
dept_budget = projects_df.groupby("Department")["Budget"].sum().reset_index()
print("\nTotal Budget by Department:\n", dept_budget)
