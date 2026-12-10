"""
22_method_chaining_pipe.py
Topic: Clean Data Pipelines using Method Chaining and pipe() in Pandas
"""

import pandas as pd

raw_data = pd.DataFrame({
    "  Employee Name ": ["  amit sharma ", "PRIYA PATEL", " rahul verma", "SNEHA NAIR  "],
    "Base_Salary": [50000, 65000, 48000, 72000],
    "Bonus_Pct": [0.10, 0.15, 0.08, 0.12]
})

# Custom transformation functions for pipe()
def clean_column_names(df):
    df = df.copy()
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    return df

def format_names(df):
    df = df.copy()
    df["employee_name"] = df["employee_name"].str.strip().str.title()
    return df

def compute_compensation(df, tax_rate=0.10):
    return df.assign(
        total_pay=lambda x: x["base_salary"] * (1 + x["bonus_pct"]),
        net_pay=lambda x: x["total_pay"] * (1 - tax_rate)
    )

# Execute readable pipeline via method chaining
processed_df = (
    raw_data
    .pipe(clean_column_names)
    .pipe(format_names)
    .pipe(compute_compensation, tax_rate=0.12)
    .sort_values(by="net_pay", ascending=False)
    .reset_index(drop=True)
)

print("Pipeline Output:\n", processed_df)
