import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client():
    with TestClient(create_app()) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize(
    ("celsius", "fahrenheit"),
    [(25, 77), (0, 32), (-40, -40), (-273.15, -459.67), (37.5, 99.5)],
)
def test_conversion(client, celsius, fahrenheit):
    response = client.get("/convert", params={"celsius": celsius})
    assert response.status_code == 200
    assert response.json()["celsius"] == celsius
    assert response.json()["fahrenheit"] == pytest.approx(fahrenheit)


@pytest.mark.parametrize("value", ["text", "nan", "inf", "-inf", "-274", "1000001"])
def test_invalid_temperature(client, value):
    response = client.get("/convert", params={"celsius": value})
    assert response.status_code == 422
    assert response.json()["detail"]


def test_missing_temperature(client):
    assert client.get("/convert").status_code == 422


def test_docs(client):
    assert client.get("/docs").status_code == 200
    assert "/convert" in client.get("/openapi.json").json()["paths"]


def test_configuration(monkeypatch):
    monkeypatch.setenv("APP_NAME", "Configured API")
    monkeypatch.setenv("APP_VERSION", "2.0.0")
    application = create_app()
    assert application.title == "Configured API"
    assert application.version == "2.0.0"
