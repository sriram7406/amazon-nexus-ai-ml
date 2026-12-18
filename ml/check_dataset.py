import pandas as pd

# Load the dataset
data = pd.read_csv("data/return_prediction/customer_returns.csv")

# Display the dataset
print(data)

# Display first 5 records
print("\nFirst 5 Records:")
print(data.head())

# Display dataset information
print("\nDataset Information:")
print(data.info())

# Display number of rows and columns
print("\nDataset Shape:")
print(data.shape)