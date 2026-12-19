"""
50_combine_first_coalesce.py
Topic: Coalescing Missing Values Across DataFrames with combine_first() and update()
"""

import pandas as pd
import numpy as np

# Primary CRM dataset (has some missing fields)
primary_crm = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 4],
    "Email": ["amit@mail.com", np.nan, "rohan@mail.com", np.nan],
    "Phone": [np.nan, "9876543210", "9123456780", np.nan]
}).set_index("Customer_ID")

# Backup billing dataset (fills in missing gaps)
backup_billing = pd.DataFrame({
    "Customer_ID": [1, 2, 3, 4],
    "Email": ["amit_old@mail.com", "priya@mail.com", np.nan, "sneha@mail.com"],
    "Phone": ["9988776655", "9000011111", np.nan, "8877665544"]
}).set_index("Customer_ID")

# 1. combine_first(): keeps non-null values from primary, fills nulls from backup
coalesced = primary_crm.combine_first(backup_billing)
print("Coalesced CRM Data (combine_first):\n", coalesced)

# 2. update(): overwrites matching non-null values from another DataFrame in-place
patch_data = pd.DataFrame({
    "Customer_ID": [2],
    "Email": ["priya_verified@mail.com"]
}).set_index("Customer_ID")

coalesced.update(patch_data)
print("\nAfter Patching Email (update):\n", coalesced)
