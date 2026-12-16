def test_get_book(client):
    response = client.get("/books/1")

    assert response.status_code == 200
    assert response.json()["title"] == "Dune"


def test_get_book_not_found(client):
    response = client.get("/books/99")

    assert response.status_code == 404
    assert response.json()["detail"] == "Book not found"


def test_borrow_free_book(client):
    response = client.post("/books/1/borrow")

    assert response.status_code == 200
    assert response.json()["borrowed"] is True


def test_borrow_taken_book(client):
    response = client.post("/books/2/borrow")

    assert response.status_code == 400
    assert response.json()["error"] == "book_error"


def test_book_is_free_at_start(client):
    response = client.get("/books/1")

    assert response.json()["borrowed"] is False


def test_borrow_missing_book(client):
    response = client.post("/books/99/borrow")

    assert response.status_code == 404
