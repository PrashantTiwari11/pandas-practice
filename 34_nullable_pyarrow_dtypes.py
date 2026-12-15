"""
34_nullable_pyarrow_dtypes.py
Topic: Nullable Extension Dtypes (Int64, string, boolean) and PyArrow Backend in Pandas
"""

import pandas as pd

# Standard NumPy int64 converts integers to float64 when None/NA is introduced.
# Nullable dtypes ('Int64', 'string', 'boolean') preserve exact types alongside pd.NA.
df = pd.DataFrame({
    "Emp_ID": pd.Series([101, 102, None, 104], dtype="Int64"),
    "Name": pd.Series(["Amit", "Priya", "Rohan", None], dtype="string"),
    "Is_Active": pd.Series([True, False, None, True], dtype="boolean"),
    "Salary": pd.Series([55000.0, 62000.0, 48000.0, None], dtype="Float64")
})

print("Nullable Extension Dtypes:\n", df)
print("\nData Types:\n", df.dtypes)

# Convert to PyArrow-backed dtypes if pyarrow is installed
try:
    arrow_df = df.convert_dtypes(dtype_backend="pyarrow")
    print("\nPyArrow-Backed Data Types:\n", arrow_df.dtypes)
except Exception as e:
    print("\nPyArrow backend note:", e)
