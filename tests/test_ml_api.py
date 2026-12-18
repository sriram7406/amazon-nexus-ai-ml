
import requests

BASE_URL = "http://127.0.0.1:8000"


def test_health():
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_return_prediction():
    data = {
        "product_price": 2500,
        "delivery_days": 7,
        "customer_rating": 2,
        "previous_returns": 3,
        "product_category": "Fashion"
    }

    response = requests.post(
        f"{BASE_URL}/predict-return",
        json=data
    )

    assert response.status_code == 200

    result = response.json()

    assert "prediction" in result
    assert "return_probability" in result
    assert 0 <= result["return_probability"] <= 1


def test_inventory_prediction():
    data = {
        "day_number": 15,
        "current_stock": 10
    }

    response = requests.post(
        f"{BASE_URL}/predict-inventory",
        json=data
    )

    assert response.status_code == 200

    result = response.json()

    assert "predicted_sales" in result
    assert "risk_level" in result
    assert result["risk_level"] in ["HIGH", "LOW"]



def test_invalid_return_input():
    data = {
        "product_price": -100,
        "delivery_days": 7,
        "customer_rating": 2,
        "previous_returns": 3,
        "product_category": "Fashion"
    }

    response = requests.post(
        f"{BASE_URL}/predict-return",
        json=data
    )

    assert response.status_code == 422


def test_invalid_inventory_input():
    data = {
        "day_number": 15,
        "current_stock": -10
    }

    response = requests.post(
        f"{BASE_URL}/predict-inventory",
        json=data
    )

    assert response.status_code == 422
