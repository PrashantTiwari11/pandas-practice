"""
72_json_lines_ndjson_io.py
Topic: Reading and Writing Line-Delimited JSON (JSONL / NDJSON) Logs in Pandas
"""

import pandas as pd
import os

logs_df = pd.DataFrame({
    "Event_ID": [1, 2, 3, 4],
    "Service": ["auth", "billing", "auth", "search"],
    "Status": [200, 200, 401, 500],
    "Latency_ms": [45, 112, 38, 840]
})

jsonl_path = "service_logs.jsonl"

# 1. Export as JSON Lines (one JSON object per line - ideal for streaming logs)
logs_df.to_json(jsonl_path, orient="records", lines=True)

# 2. Inspect raw JSONL content
with open(jsonl_path, "r", encoding="utf-8") as f:
    print("Raw JSONL File Content:\n" + f.read())

# 3. Read back in chunks just like a large CSV
error_rows = []
for chunk in pd.read_json(jsonl_path, lines=True, chunksize=2):
    error_rows.append(chunk[chunk["Status"] >= 400])

errors_df = pd.concat(error_rows, ignore_index=True)
print("Filtered Error Events (Status >= 400):\n", errors_df)

# Clean up temporary file
if os.path.exists(jsonl_path):
    os.remove(jsonl_path)
