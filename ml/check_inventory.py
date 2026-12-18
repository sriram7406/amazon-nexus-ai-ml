import pandas as pd
data = pd.read_csv(
    "data/inventory_prediction/inventory_data.csv"
)

print("INVENTORY DATASET:")
print(data)
print("\nFIRST 5 RECORDS:")
print(data.head())
print("\nDATASET INFORMATION:")
print(data.info())
print("\nDATASET SHAPE:")
print(data.shape)