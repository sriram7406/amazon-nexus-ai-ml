
import joblib
import pandas as pd

# Load trained inventory model
model = joblib.load(
    "ml/saved_models/inventory_model.pkl"
)

# Get user inputs
day_number = int(input("Enter future day number: "))
current_stock = int(input("Enter current available stock: "))

# Prepare prediction input
future_data = pd.DataFrame({
    "day_number": [day_number]
})

# Predict future sales
predicted_sales = model.predict(future_data)[0]

# Calculate stock shortage
required_stock = max(0, predicted_sales - current_stock)

# Display results
print("\nINVENTORY RISK REPORT")
print("---------------------")

print("Predicted sales:", round(max(0, predicted_sales), 2))
print("Current stock:", current_stock)
print("Additional stock required:", round(required_stock, 2))

if current_stock < predicted_sales:
    print("Risk Level: HIGH")
    print("Warning: Possible stock shortage!")
else:
    print("Risk Level: LOW")
    print("Stock appears sufficient for predicted sales.")
