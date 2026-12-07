from fastapi.testclient import TestClient

from flashcards_api import app

client = TestClient(app)


def test_get_cards_returns_list():
    response = client.get("/cards")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_404_error():
    response = client.get("/cards/99")
    assert response.status_code == 404
    assert response.json()["detail"] == "Card not found"


def test_send_new_card():
    response = client.post("/cards", json={"question": "Co znaczy 500?", "answer": "Server error"})
    assert response.status_code == 201
    assert response.json()["answer"] == "Server error"