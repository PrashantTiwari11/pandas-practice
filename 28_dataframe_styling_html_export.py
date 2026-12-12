"""
28_dataframe_styling_html_export.py
Topic: Conditional Formatting and HTML Report Styling with DataFrame.style in Pandas
"""

import pandas as pd

sales_report = pd.DataFrame({
    "Region": ["West", "North", "South", "East"],
    "Target": [100000, 120000, 90000, 80000],
    "Achieved": [115000, 108000, 96000, 68000]
})

sales_report["Achievement_Pct"] = (sales_report["Achieved"] / sales_report["Target"]) * 100

# 1. Build a styled table with number formatting and conditional highlights
styled_report = (
    sales_report.style
    .format({
        "Target": "₹{:,.0f}",
        "Achieved": "₹{:,.0f}",
        "Achievement_Pct": "{:.1f}%"
    })
    .highlight_max(subset=["Achieved"], color="#d4edda")
    .highlight_min(subset=["Achieved"], color="#f8d7da")
    .set_caption("Quarterly Regional Sales Performance")
)

# 2. Render to HTML string (ready for reports or dashboards)
html_output = styled_report.to_html()
print("Generated HTML length:", len(html_output), "characters")
print("\nUnderlying DataFrame:\n", sales_report)
