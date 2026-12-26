"""
80_groupby_nth_first_last.py
Topic: Selecting First, Last, and Nth Records per Group using groupby() in Pandas
"""

import pandas as pd

logs = pd.DataFrame({
    "User": ["Amit", "Amit", "Amit", "Priya", "Priya", "Priya"],
    "Timestamp": pd.to_datetime([
        "2026-12-20 09:00", "2026-12-20 11:30", "2026-12-20 17:45",
        "2026-12-20 09:15", "2026-12-20 12:00", "2026-12-20 18:10"
    ]),
    "Action": ["Login", "Upload", "Logout", "Login", "Download", "Logout"]
}).sort_values(["User", "Timestamp"])

# 1. First and last action per user
first_action = logs.groupby("User").first().reset_index()
last_action = logs.groupby("User").last().reset_index()

# 2. Exactly the 2nd event (0-indexed position 1) per user
second_action = logs.groupby("User").nth(1).reset_index()

print("First Action per User:\n", first_action)
print("\nSecond Action per User (nth(1)):\n", second_action)
print("\nLast Action per User:\n", last_action)
