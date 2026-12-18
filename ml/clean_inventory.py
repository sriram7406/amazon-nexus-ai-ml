import pandas as pd
data = pd.read_csv(
    "data/inventory_prediction/inventory_data.csv"
)
print("Missing values:")
print(data.isnull().sum())
print("Duplicate rows:")
print(data.duplicated().sum())
print("Dataset shape before cleaning:")
print(data.shape)
data = data.drop_duplicates()
data = data.dropna()
print("Dataset shape after cleaning:")
print(data.shape)
