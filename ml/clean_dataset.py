import pandas as pd

# Load dataset
data = pd.read_csv("data/return_prediction/customer_returns.csv")

# Check missing values
print("Missing Values:")
print(data.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(data.duplicated().sum())

# Check dataset information
print("\nDataset Information:")
print(data.info())

# Check target distribution
print("\nReturn Distribution:")
print(data["returned"].value_counts())