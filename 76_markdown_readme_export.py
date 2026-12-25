"""
76_markdown_readme_export.py
Topic: Formatting DataFrames as Markdown Tables for GitHub READMEs & Reports
"""

import pandas as pd

summary = pd.DataFrame({
    "Module": ["Data Cleaning", "GroupBy & Agg", "Time Series", "Merging & Joins"],
    "Files_Completed": [16, 14, 18, 12],
    "Completion_Pct": [100.0, 100.0, 95.5, 100.0]
})

# Export to Markdown (requires 'tabulate' package; includes simple fallback)
try:
    md_table = summary.to_markdown(index=False, floatfmt=".1f")
except ImportError:
    headers = "| " + " | ".join(summary.columns) + " |"
    sep = "| " + " | ".join(["---"] * len(summary.columns)) + " |"
    rows = [
        "| " + " | ".join(f"{v:.1f}" if isinstance(v, float) else str(v) for v in row) + " |"
        for row in summary.itertuples(index=False, name=None)
    ]
    md_table = "\n".join([headers, sep] + rows)

print("Generated Markdown Table:\n")
print(md_table)
