import pandas as pd
import numpy as np
data = pd.read_csv(
    "data/inventory_prediction/inventory_data.csv"
)
data["date"] = pd.to_datetime(data["date"])
data = data.sort_values("date")
data["day_number"] = np.arange(len(data))
X = data[["day_number"]]
y = data["units_sold"]
print("Prepared Inventory Data:")
print(data)

print("\nInput Shape:", X.shape)
print("Target Shape:", y.shape)
