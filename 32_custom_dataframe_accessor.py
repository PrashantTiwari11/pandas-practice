"""
32_custom_dataframe_accessor.py
Topic: Extending Pandas with Custom DataFrame Accessors (@register_dataframe_accessor)
"""

import pandas as pd

# Register a custom namespace '.sales' on all DataFrames
@pd.api.extensions.register_dataframe_accessor("sales")
class SalesAccessor:
    def __init__(self, pandas_obj):
        self._validate(pandas_obj)
        self._obj = pandas_obj

    @staticmethod
    def _validate(obj):
        required = {"Price", "Quantity"}
        if not required.issubset(obj.columns):
            raise AttributeError(f"DataFrame must contain columns: {required}")

    def total_revenue(self):
        return (self._obj["Price"] * self._obj["Quantity"]).sum()

    def add_gst(self, rate=0.18):
        df = self._obj.copy()
        df["Gross_Amount"] = df["Price"] * df["Quantity"]
        df["Total_With_GST"] = (df["Gross_Amount"] * (1 + rate)).round(2)
        return df


# Use the custom '.sales' accessor on a DataFrame
orders_df = pd.DataFrame({
    "Item": ["Router", "Switch", "Ethernet Cable"],
    "Price": [2500, 4000, 300],
    "Quantity": [2, 1, 5]
})

print("Total Net Revenue:", orders_df.sales.total_revenue())
print("\nOrders with 18% GST:\n", orders_df.sales.add_gst(rate=0.18))
