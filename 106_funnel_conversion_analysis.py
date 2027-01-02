"""
106_funnel_conversion_analysis.py
Topic: Product Funnel Drop-Off and Step-to-Step Conversion Analysis in Pandas
"""

import pandas as pd

events = pd.DataFrame({
    "User_ID": [
        1, 1, 1, 1,
        2, 2, 2,
        3, 3,
        4, 4, 4, 4,
        5
    ],
    "Stage": [
        "Visit", "View_Product", "Add_to_Cart", "Purchase",
        "Visit", "View_Product", "Add_to_Cart",
        "Visit", "View_Product",
        "Visit", "View_Product", "Add_to_Cart", "Purchase",
        "Visit"
    ]
})

stage_order = ["Visit", "View_Product", "Add_to_Cart", "Purchase"]

# Count unique users reaching each funnel stage
funnel = (
    events.groupby("Stage")["User_ID"]
    .nunique()
    .reindex(stage_order)
    .reset_index(name="Users")
)

# Calculate overall conversion (vs. Visit) and step-over-step conversion
funnel["Overall_Conv_Pct"] = (funnel["Users"] / funnel.loc[0, "Users"] * 100).round(1)
funnel["Step_Conv_Pct"] = (funnel["Users"] / funnel["Users"].shift(1) * 100).fillna(100.0).round(1)
funnel["Drop_Off_Users"] = funnel["Users"].shift(1).sub(funnel["Users"]).fillna(0).astype(int)

print("Product Funnel Conversion Report:\n", funnel)
