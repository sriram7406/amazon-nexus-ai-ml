
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_get_products():
    response = client.get("/products/")

    assert response.status_code == 200
def test_get_product_by_id():
    product_id = "6b24cb42796df608e6971eab"

    response = client.get(f"/products/{product_id}")

    assert response.status_code == 200

def test_get_product_not_found():
    response = client.get(
        "/products/000000000000000000000000"
    )

    assert response.status_code == 404
