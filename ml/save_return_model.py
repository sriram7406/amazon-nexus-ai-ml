import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Load dataset
data = pd.read_csv(
    "data/return_prediction/customer_returns.csv"
)

# Separate features and target
X = data.drop("returned", axis=1)
y = data["returned"]

# Convert categories into numerical values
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

# Train model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Save trained model and feature columns
joblib.dump(
    {
        "model": model,
        "features": X.columns.tolist()
    },
    "ml/saved_models/return_model.pkl"
)

print("Return Prediction Model Saved Successfully!")