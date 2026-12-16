"""
40_dataframe_validation_testing.py
Topic: Schema Validation and Unit Testing DataFrames with pd.testing in Pandas
"""

import pandas as pd

def clean_sales_data(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()
    cleaned["City"] = cleaned["City"].str.strip().str.title()
    cleaned["Revenue"] = cleaned["Revenue"].fillna(0).astype(int)
    return cleaned

# 1. Input and expected DataFrames
raw_input = pd.DataFrame({
    "City": ["  rajkot ", "MUMBAI", " surat"],
    "Revenue": [5000.0, None, 3200.0]
})

expected_output = pd.DataFrame({
    "City": ["Rajkot", "Mumbai", "Surat"],
    "Revenue": [5000, 0, 3200]
})

actual_output = clean_sales_data(raw_input)

# 2. Validate exact DataFrame equality (values, index, and dtypes)
pd.testing.assert_frame_equal(actual_output, expected_output)
print("assert_frame_equal passed! Output matches expected schema and values.")

# 3. Lightweight schema & business-rule assertions
assert actual_output["Revenue"].ge(0).all(), "Revenue must be non-negative"
assert actual_output["City"].isnull().sum() == 0, "City column contains nulls"
print("All data quality assertions passed successfully!")
