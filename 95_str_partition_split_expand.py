"""
95_str_partition_split_expand.py
Topic: Splitting Structured Strings with .str.split(expand=True) and .str.partition()
"""

import pandas as pd

df = pd.DataFrame({
    "Full_Path": [
        "2026/12/invoice_101.pdf",
        "2026/11/report_202.csv",
        "2026/10/backup_archive_01.zip"
    ],
    "Log_Line": [
        "ERROR: Database connection timed out",
        "WARNING: High memory usage: 89%",
        "INFO: Daily backup completed"
    ]
})

# 1. Split fixed-depth path into separate columns
df[["Year", "Month", "Filename"]] = df["Full_Path"].str.split("/", expand=True)

# 2. partition() splits on the FIRST delimiter only (preserves extra colons in message)
log_parts = df["Log_Line"].str.partition(": ")
df["Level"] = log_parts[0]
df["Message"] = log_parts[2]

print("Parsed Paths & Log Entries:\n", df[["Year", "Month", "Filename", "Level", "Message"]])
