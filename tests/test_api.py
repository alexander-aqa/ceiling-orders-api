import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "message" in data

def test_create_order_success():
    payload = {
        "client_name": "Тестовый клиент",
        "room_width": 4.5,
        "room_length": 3.0,
        "ceiling_type": "матовый"
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["client_name"] == payload["client_name"]
    assert data["area"] == 4.5 * 3.0
    assert data["price"] == 4.5 * 3.0 * 1000
    assert data["status"] == "создан"
    assert "order_id" in data

def test_create_order_invalid():
    payload = {
        "client_name": "",      # пустое имя
        "room_width": -5,       # отрицательная ширина
        "room_length": 3.0
    }
    response = client.post("/orders", json=payload)
    # Ожидаем ошибку валидации
    assert response.status_code in [400, 422]

