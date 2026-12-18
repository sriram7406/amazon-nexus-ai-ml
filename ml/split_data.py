import pandas as pd

from sklearn.model_selection import train_test_split

# Load dataset
data = pd.read_csv(
    "data/return_prediction/customer_returns.csv"
)

# Separate features and target
X = data.drop("returned", axis=1)
y = data["returned"]

# Convert category into numerical values
X = pd.get_dummies(
    X,
    columns=["product_category"],
    dtype=int
)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Display dataset sizes
print("Training Features:", X_train.shape)
print("Testing Features:", X_test.shape)

print("Training Labels:", y_train.shape)
print("Testing Labels:", y_test.shape)

print("\nTraining Data:")
print(X_train)

print("\nTesting Data:")
print(X_test)