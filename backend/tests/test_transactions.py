import pytest
from fastapi.testclient import TestClient

from app.main import app, transactions

client = TestClient(app)


@pytest.fixture(autouse=True)
def clear_transactions():
    transactions.clear()
    yield
    transactions.clear()


def test_create_transaction():
    response = client.post(
        "/transactions",
        json={"type": "income", "amount": 1000, "category": "salary"},
    )
    assert response.status_code == 201
    assert response.json()["id"] == 1


def test_list_transactions():
    client.post(
        "/transactions",
        json={"type": "expense", "amount": 50, "category": "food"},
    )
    response = client.get("/transactions")
    assert response.status_code == 200
    assert len(response.json()) == 1


def test_rejects_non_positive_amount():
    response = client.post(
        "/transactions",
        json={"type": "expense", "amount": -5, "category": "food"},
    )
    assert response.status_code == 422


def test_summary():
    client.post("/transactions", json={"type": "income", "amount": 1000, "category": "salary"})
    client.post("/transactions", json={"type": "expense", "amount": 250, "category": "rent"})
    response = client.get("/summary")
    assert response.json() == {"income": 1000.0, "expense": 250.0, "balance": 750.0}