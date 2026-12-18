
import pandas as pd
import joblib

from sklearn.linear_model import LinearRegression

# Step 1: Load inventory dataset
data = pd.read_csv(
    "data/inventory_prediction/inventory_data.csv"
)

# Step 2: Convert date column
data["date"] = pd.to_datetime(data["date"])

# Step 3: Sort records by date
data = data.sort_values("date")

# Step 4: Create day number
data["day_number"] = range(len(data))

# Step 5: Prepare input features
X = data[["day_number"]]

# Step 6: Prepare target
y = data["units_sold"]

# Step 7: Create model
model = LinearRegression()

# Step 8: Train model
model.fit(X, y)

# Step 9: Save trained model
joblib.dump(
    model,
    "ml/saved_models/inventory_model.pkl"
)

print("Inventory model trained successfully!")
print("Model saved successfully!")
