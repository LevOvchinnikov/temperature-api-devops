import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client():
    with TestClient(create_app()) as test_client:
        yield test_client


def test_metrics_endpoint_available(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/plain")
    body = response.text
    assert "http_requests_total" in body
    assert "http_request_duration_seconds" in body
    assert "http_requests_in_progress" in body


def test_metrics_record_requests_and_errors(client):
    assert client.get("/health").status_code == 200
    assert client.get("/convert", params={"celsius": 25}).status_code == 200
    assert client.get("/convert", params={"celsius": "bad"}).status_code == 422
    assert client.get("/does-not-exist").status_code == 404

    metrics_text = client.get("/metrics").text

    assert (
        'http_requests_total{handler="/health",method="GET",status="200"} 1.0'
        in metrics_text
    )
    assert (
        'http_requests_total{handler="/convert",method="GET",status="200"} 1.0'
        in metrics_text
    )
    assert (
        'http_requests_total{handler="/convert",method="GET",status="422"} 1.0'
        in metrics_text
    )
    assert (
        'http_requests_total{handler="unmatched",method="GET",status="404"} 1.0'
        in metrics_text
    )
    assert 'handler="/metrics"' not in metrics_text
    assert (
        'http_request_duration_seconds_count{handler="/convert",method="GET"} 2.0'
        in metrics_text
    )
