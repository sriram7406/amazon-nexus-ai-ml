import pandas as pd
import joblib

# Load saved model
saved_data = joblib.load(
    "ml/saved_models/return_model.pkl"
)

model = saved_data["model"]
features = saved_data["features"]

# Create new customer data
new_customer = pd.DataFrame([{
    "product_price": 2500,
    "delivery_days": 7,
    "customer_rating": 2,
    "previous_returns": 3,
    "product_category": "Fashion"
}])

# Convert category into numerical columns
new_customer = pd.get_dummies(
    new_customer,
    columns=["product_category"],
    dtype=int
)

# Match training feature columns
new_customer = new_customer.reindex(
    columns=features,
    fill_value=0
)

# Predict return
prediction = model.predict(new_customer)[0]

# Predict probability
probability = model.predict_proba(new_customer)[0][1]

# Display result
print("RETURN PREDICTION RESULT")

if prediction == 1:
    print("Prediction: Product likely to be returned")
else:
    print("Prediction: Product likely not to be returned")

print("Return Probability:", round(probability * 100, 2), "%")