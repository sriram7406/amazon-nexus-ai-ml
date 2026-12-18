
import joblib
import pandas as pd

# Load trained inventory model
model = joblib.load(
    "ml/saved_models/inventory_model.pkl"
)

# Ask user for future day number
day_number = int(input("Enter future day number (15 or above): "))

if day_number < 15:
    print("Please enter 15 or a higher number.")
else:
    # Prepare input
    future_data = pd.DataFrame({
        "day_number": [day_number]
    })

    # Predict sales
    prediction = model.predict(future_data)[0]

    print("\nINVENTORY FORECAST")
    print("------------------")
    print("Future day:", day_number)
    print("Predicted units sold:", round(max(0, prediction), 2))
