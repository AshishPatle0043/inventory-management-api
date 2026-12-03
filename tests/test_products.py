from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200


def test_create_product():

    response = client.post(
        "/products/",
        json={
            "name": "Keyboard",
            "category": "Electronics",
            "price": 1500,
            "stock": 20
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Keyboard"


def test_invalid_product():

    response = client.post(
        "/products/",
        json={
            "name": "Keyboard",
            "category": "Electronics",
            "price": -100,
            "stock": 20
        }
    )

    assert response.status_code == 422


def test_product_pagination():

    response = client.get("/products/?page=1&size=5")

    assert response.status_code == 200
    assert "items" in response.json()
    assert "total" in response.json()