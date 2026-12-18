import pandas as pd
import joblib
import matplotlib.pyplot as plt

# Load inventory dataset
data = pd.read_csv("data/inventory_prediction/inventory_data.csv")

# Convert date column and sort records
data["date"] = pd.to_datetime(data["date"])
data = data.sort_values("date").reset_index(drop=True)

# Create day_number column
data["day_number"] = range(len(data))

# Load trained inventory model
model = joblib.load("ml/saved_models/inventory_model.pkl")

# Prepare input data
X = data[["day_number"]]
actual_sales = data["units_sold"]

# Generate predictions
predicted_sales = model.predict(X)

# Create chart
plt.figure(figsize=(10, 6))

plt.plot(
    data["day_number"],
    actual_sales,
    marker="o",
    label="Actual Sales"
)

plt.plot(
    data["day_number"],
    predicted_sales,
    marker="x",
    linestyle="--",
    label="Predicted Sales"
)

plt.title("Amazon NexusAI Inventory Sales Forecast")
plt.xlabel("Day Number")
plt.ylabel("Units Sold")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Save chart
plt.savefig("ml/inventory_forecast.png")
plt.show()

print("Inventory visualization created successfully!")
print("Saved at: ml/inventory_forecast.png")