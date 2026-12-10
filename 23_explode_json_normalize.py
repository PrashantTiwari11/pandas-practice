"""
23_explode_json_normalize.py
Topic: Handling Nested Lists with explode() and Nested JSON with json_normalize()
"""

import pandas as pd

# 1. Exploding list-like column values into separate rows
orders = pd.DataFrame({
    "Order_ID": [101, 102, 103],
    "Customer": ["Amit", "Priya", "Rohan"],
    "Items": [["Laptop", "Mouse"], ["Keyboard"], ["Monitor", "HDMI Cable", "Stand"]]
})

exploded_orders = orders.explode("Items").reset_index(drop=True)
print("Exploded Orders:\n", exploded_orders)

# 2. Flattening nested JSON/dictionary structures using pd.json_normalize()
nested_api_response = [
    {"id": 1, "user": {"name": "Sneha", "city": "Rajkot"}, "metrics": {"orders": 5, "spend": 4200}},
    {"id": 2, "user": {"name": "Vikram", "city": "Surat"}, "metrics": {"orders": 3, "spend": 2850}}
]

flat_df = pd.json_normalize(nested_api_response)
print("\nFlattened JSON DataFrame:\n", flat_df)
