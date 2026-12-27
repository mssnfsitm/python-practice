import pytest
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

EXPENSES = [
    {"name": "coffee", "amount": 45},
    {"name": "shoes", "amount": 199},
    {"name": "lunch", "amount": 30},
]


@pytest.fixture
def auth_headers(monkeypatch):
    monkeypatch.setenv("API_KEY", "test-key")
    return {"X-API-Key": "test-key"}


def test_summary_returns_total_and_count(auth_headers):
    response = client.post("/v1/expenses/summary", json=EXPENSES, headers=auth_headers)

    assert response.status_code == 200
    assert response.json() == {"total": 274, "count": 3}


def test_summary_filters_by_min_amount(auth_headers):
    response = client.post(
        "/v1/expenses/summary",
        params={"min_amount": 40},
        json=EXPENSES,
        headers=auth_headers,
    )

    assert response.status_code == 200
    assert response.json() == {"total": 244, "count": 2}


def test_summary_rejects_wrong_key(auth_headers):
    response = client.post(
        "/v1/expenses/summary", json=EXPENSES, headers={"X-API-Key": "wrong"}
    )

    assert response.status_code == 401
