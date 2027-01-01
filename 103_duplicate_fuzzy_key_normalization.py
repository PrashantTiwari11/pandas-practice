"""
103_duplicate_fuzzy_key_normalization.py
Topic: Normalizing Messy Entity Names to Deduplicate Near-Match Records in Pandas
"""

import pandas as pd

vendors = pd.DataFrame({
    "Vendor_ID": [1, 2, 3, 4, 5],
    "Raw_Name": [
        "Tata Consultancy Services Ltd.",
        "tata consultancy services limited",
        "Infosys Pvt. Ltd.",
        "INFOSYS PVT LTD",
        "Wipro Technologies"
    ],
    "Spend_Lakhs": [120, 80, 95, 55, 70]
})

# Create a canonical matching key by lowercasing, stripping punctuation & suffixes
vendors["Match_Key"] = (
    vendors["Raw_Name"]
    .str.lower()
    .str.replace(r"\b(pvt|private|ltd|limited|inc|corp)\b\.?", "", regex=True)
    .str.replace(r"[^a-z0-9\s]", "", regex=True)
    .str.replace(r"\s+", " ", regex=True)
    .str.strip()
)

print("Normalized Vendor Keys:\n", vendors[["Vendor_ID", "Raw_Name", "Match_Key", "Spend_Lakhs"]])

# Aggregate spend by canonical vendor key
consolidated = vendors.groupby("Match_Key", as_index=False).agg(
    Canonical_Name=("Raw_Name", "first"),
    Records_Merged=("Vendor_ID", "count"),
    Total_Spend_Lakhs=("Spend_Lakhs", "sum")
)

print("\nConsolidated Vendor Spend:\n", consolidated)
