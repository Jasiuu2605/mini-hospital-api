from fastapi.testclient import TestClient

from main import app


def test_root():
    with TestClient(app) as client:
        response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {"message": "Mini Hospital API is running"}


def test_invalid_request_status():
    with TestClient(app) as client:
        response = client.patch(
            "/requests/1/status",
            params={"status": "invalid"},
        )
    assert response.status_code == 422


def test_request_not_found():
    with TestClient(app) as client:
        response = client.get("/requests/999999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Request not found"}
