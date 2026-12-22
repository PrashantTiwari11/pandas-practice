"""
62_window_sessionization.py
Topic: User Clickstream Sessionization using shift() and cumsum() in Pandas
"""

import pandas as pd

# User activity events (a gap > 30 minutes starts a new session)
events = pd.DataFrame({
    "User_ID": [1, 1, 1, 1, 2, 2, 2],
    "Timestamp": pd.to_datetime([
        "2026-12-20 10:00",
        "2026-12-20 10:12",
        "2026-12-20 11:05",  # > 30 min gap -> new session
        "2026-12-20 11:18",
        "2026-12-20 14:00",
        "2026-12-20 14:45",  # > 30 min gap -> new session
        "2026-12-20 14:55"
    ]),
    "Page": ["Home", "Product", "Cart", "Checkout", "Home", "Search", "Product"]
}).sort_values(["User_ID", "Timestamp"])

# 1. Time gap from the previous event per user
events["Prev_Time"] = events.groupby("User_ID")["Timestamp"].shift(1)
events["Gap_Mins"] = (events["Timestamp"] - events["Prev_Time"]).dt.total_seconds() / 60

# 2. Flag new sessions where gap > 30 min (or first event)
events["New_Session"] = (events["Gap_Mins"].isna()) | (events["Gap_Mins"] > 30)

# 3. Assign sequential Session_ID per user
events["Session_ID"] = events.groupby("User_ID")["New_Session"].cumsum()

print("Sessionized Clickstream:\n", events[["User_ID", "Timestamp", "Page", "Gap_Mins", "Session_ID"]])
