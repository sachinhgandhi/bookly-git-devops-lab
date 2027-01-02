from unittest.mock import Mock
from uuid import uuid4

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


@pytest.fixture
def book():
    return Book(
        title="Clean Code",
        author="Robert Martin",
        isbn="9780132350884",
    )


def test_list_books(session, book):
    session.exec.return_value.all.return_value = [book]

    response = client.get("/books")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["title"] == book.title


def test_get_book(session, book):
    session.get.return_value = book

    response = client.get(f"/books/{book.id}")

    assert response.status_code == 200
    assert response.json()["title"] == book.title


def test_get_book_not_found(session):
    session.get.return_value = None

    response = client.get(f"/books/{uuid4()}")

    assert response.status_code == 404


def test_delete_book(session, book):
    session.get.return_value = book

    response = client.delete(f"/books/{book.id}")

    assert response.status_code == 204
    assert response.content == b""
    session.delete.assert_called_once_with(book)
    session.commit.assert_called_once()


def test_delete_book_not_found(session):
    session.get.return_value = None

    response = client.delete(f"/books/{uuid4()}")

    assert response.status_code == 404
    session.delete.assert_not_called()
