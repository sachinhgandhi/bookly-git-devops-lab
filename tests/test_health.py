from unittest.mock import MagicMock, patch

from fastapi.testclient import TestClient
from sqlalchemy.exc import SQLAlchemyError

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_readiness():
    engine = MagicMock()

    with patch("app.health.get_engine", return_value=engine):
        response = client.get("/ready")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_readiness_database_unavailable():
    engine = MagicMock()
    engine.connect.side_effect = SQLAlchemyError("Connection failed")

    with patch("app.health.get_engine", return_value=engine):
        response = client.get("/ready")

    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}
