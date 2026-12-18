import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# Step 1: Load dataset
data = pd.read_csv(
    "data/return_prediction/customer_returns.csv"
)

# Step 2: Separate features and target
X = data.drop("returned", axis=1)
y = data["returned"]

# Step 3: Convert category into numbers
X = pd.get_dummies(
    X,
    columns=["product_category"],
    dtype=int
)

# Step 4: Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# Step 5: Create Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Step 6: Train the model
model.fit(X_train, y_train)

# Step 7: Display training success
print("Return Prediction Model Trained Successfully!")

# Step 8: Display predictions
predictions = model.predict(X_test)

print("\nActual Values:")
print(y_test.values)

print("\nPredicted Values:")
print(predictions)