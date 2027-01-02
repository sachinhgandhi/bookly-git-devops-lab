from unittest.mock import Mock

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session

from app.database import get_session
from app.main import app
from app.models import Book

client = TestClient(app)


@pytest.fixture
def session():
    mock_session = Mock(spec=Session)
    app.dependency_overrides[get_session] = lambda: mock_session

    try:
        yield mock_session
    finally:
        app.dependency_overrides.pop(get_session, None)


def test_create_book(session):
    response = client.post(
        "/books",
        json={
            "title": "Clean Code",
            "author": "Robert Martin",
            "isbn": "9780132350884",
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Clean Code"
    session.commit.assert_called_once()


def test_update_book(session):
    book = Book(
        title="Original Title",
        author="Original Author",
        isbn="1234567890",
    )

    session.get.return_value = book

    response = client.put(
        f"/books/{book.id}",
        json={
            "title": "Updated Title",
            "author": "Updated Author",
            "isbn": "1234567890",
        },
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
    session.commit.assert_called_once()
