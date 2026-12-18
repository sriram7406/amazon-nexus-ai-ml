
import requests

BASE_URL = "http://127.0.0.1:8000"

# Test return prediction
return_data = {
    "product_price": 2500,
    "delivery_days": 7,
    "customer_rating": 2,
    "previous_returns": 3,
    "product_category": "Fashion"
}

return_response = requests.post(
    f"{BASE_URL}/predict-return",
    json=return_data
)

print("\nRETURN PREDICTION")
print("-----------------")
print("Status:", return_response.status_code)
print("Result:", return_response.json())


# Test inventory prediction
inventory_data = {
    "day_number": 15,
    "current_stock": 10
}

inventory_response = requests.post(
    f"{BASE_URL}/predict-inventory",
    json=inventory_data
)

print("\nINVENTORY PREDICTION")
print("--------------------")
print("Status:", inventory_response.status_code)
print("Result:", inventory_response.json())
