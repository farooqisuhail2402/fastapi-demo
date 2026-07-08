from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "UP"
    }


def test_create_product():
    response = client.post(
        "/products",
        json={
            "name": "Laptop",
            "price": 65000
        },
    )

    assert response.status_code == 201

    body = response.json()

    assert body["name"] == "Laptop"
    assert body["price"] == 65000


def test_get_products():
    response = client.get("/products")

    assert response.status_code == 200