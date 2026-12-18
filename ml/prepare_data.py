import pandas as pd

# Load dataset
data = pd.read_csv(
    "data/return_prediction/customer_returns.csv"
)

# Separate input features
X = data.drop("returned", axis=1)

# Separate target
y = data["returned"]

# Convert categorical column into numerical columns
X = pd.get_dummies(
    X,
    columns=["product_category"],
    dtype=int
)

# Display prepared features
print("Prepared Features:")
print(X)

# Display target values
print("\nTarget Values:")
print(y)

# Display final shape
print("\nFeature Shape:")
print(X.shape)

print("\nTarget Shape:")
print(y.shape)