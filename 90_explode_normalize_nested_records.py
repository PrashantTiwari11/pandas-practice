"""
90_explode_normalize_nested_records.py
Topic: Flattening Nested Lists of Dicts with explode() and json_normalize()
"""

import pandas as pd

# Typical API order payload containing nested line items
orders = pd.DataFrame({
    "Order_ID": [501, 502],
    "Customer": ["Amit", "Priya"],
    "Items": [
        [{"sku": "LAP-01", "qty": 1, "price": 55000}, {"sku": "MOU-02", "qty": 2, "price": 800}],
        [{"sku": "MON-03", "qty": 1, "price": 14000}]
    ]
})

# 1. Explode list of dicts into one row per line item
exploded = orders.explode("Items").reset_index(drop=True)

# 2. Normalize the dict column into flat columns and join back
item_details = pd.json_normalize(exploded["Items"])
flat_orders = pd.concat([exploded.drop(columns=["Items"]), item_details], axis=1)
flat_orders["Line_Total"] = flat_orders["qty"] * flat_orders["price"]

print("Flattened Order Line Items:\n", flat_orders)
