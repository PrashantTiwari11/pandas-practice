"""
74_regex_str_replace_cleanup.py
Topic: Cleaning Messy Real-World Text with Regex .str.replace() in Pandas
"""

import pandas as pd
import re

df = pd.DataFrame({
    "Raw_Price": ["Rs. 1,499/-", "INR 2,850.50", "₹999", "  1,200.00 rs "],
    "Raw_Phone": ["+91-98765-43210", "(091) 91234 56780", "99887.76655", "91-9876500112"]
})

# 1. Strip currency symbols, letters, commas, and trailing slashes using regex
df["Clean_Price"] = (
    df["Raw_Price"]
    .str.replace(r"[^0-9.]", "", regex=True)
    .str.strip(".")
    .astype(float)
)

# 2. Extract last 10 digits of phone numbers after stripping non-digits
df["Clean_Phone"] = (
    df["Raw_Phone"]
    .str.replace(r"\D", "", regex=True)
    .str[-10:]
)

print("Cleaned Currency & Phone Columns:\n", df)
