"""
68_data_dictionary_profiler.py
Topic: Automated Data Dictionary & Quality Profiler Function in Pandas
"""

import pandas as pd

def build_data_dictionary(df: pd.DataFrame) -> pd.DataFrame:
    """Returns a concise metadata and quality profile for every column."""
    profile = []
    for col in df.columns:
        series = df[col]
        missing_count = int(series.isna().sum())
        missing_pct = round((missing_count / len(df)) * 100, 1)
        sample_val = series.dropna().iloc[0] if series.notna().any() else None
        profile.append({
            "Column": col,
            "Dtype": str(series.dtype),
            "Non_Null": int(series.notna().sum()),
            "Missing_Pct": missing_pct,
            "Unique_Values": int(series.nunique(dropna=True)),
            "Sample_Value": sample_val
        })
    return pd.DataFrame(profile)

# Test profiler on a mixed-type dataset
customers = pd.DataFrame({
    "Customer_ID": [101, 102, 103, 104],
    "Name": ["Amit", "Priya", None, "Sneha"],
    "City": ["Rajkot", "Surat", "Rajkot", "Ahmedabad"],
    "Annual_Spend": [45000.0, 62000.5, 18500.0, None],
    "Is_Verified": [True, True, False, True]
})

data_dict = build_data_dictionary(customers)
print("Automated Data Dictionary:\n", data_dict.to_string(index=False))
