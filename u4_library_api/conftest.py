import pytest
from fastapi.testclient import TestClient

from main import BOOKS, app


@pytest.fixture
def client():
    BOOKS[1]["borrowed"] = False
    with TestClient(app) as test_client:
        yield test_client
