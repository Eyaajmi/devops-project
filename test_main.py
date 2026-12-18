from fastapi.testclient import TestClient
from main import app, items

client = TestClient(app)


def setup_function():
    
    items.clear()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_items():
    response = client.post("/items", json={"name": "stylo", "price": 1.5})
    assert response.status_code == 201

    response = client.get("/items")
    assert response.json() == [{"name": "stylo", "price": 1.5}]


def test_get_unknown_item_returns_404():
    response = client.get("/items/99")
    assert response.status_code == 404


def test_invalid_item_returns_422():
    response = client.post("/items", json={"name": "stylo"})
    assert response.status_code == 422