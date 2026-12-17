"""
43_regex_str_extract.py
Topic: Extracting Structured Fields from Text using Regex (.str.extract & .str.extractall)
"""

import pandas as pd

logs = pd.DataFrame({
    "Raw_Log": [
        "ORDER #1042 | User: amit_t | Total: Rs.1,499 | Phone: 9876543210",
        "ORDER #1043 | User: priya_p | Total: Rs.2,850 | Phone: 9123456780",
        "ORDER #1044 | User: rohan_v | Total: Rs.999 | Phone: 9988776655"
    ]
})

# 1. Extract multiple named capture groups into separate columns in one pass
pattern = r"ORDER #(?P<Order_ID>\d+).*?User: (?P<Username>\w+).*?Rs\.(?P<Amount>[\d,]+).*?Phone: (?P<Phone>\d{10})"
extracted = logs["Raw_Log"].str.extract(pattern)

# Clean numeric Amount column
extracted["Amount"] = extracted["Amount"].str.replace(",", "", regex=False).astype(int)

print("Extracted Structured Columns:\n", extracted)

# 2. Extract all hashtags from social media captions using .str.extractall()
posts = pd.Series([
    "Learning #python and #pandas for #datascience",
    "Building web apps with #react and #nodejs"
])
hashtags = posts.str.extractall(r"(#\w+)")
print("\nAll Extracted Hashtags:\n", hashtags)
