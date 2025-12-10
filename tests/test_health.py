from fastapi.testclient import TestClient
from app.main import app


def test_health_check_docs():
    """
    Проверка запуска приложения и доступности документации.
    """
    with TestClient(app) as client:
        response = client.get("/docs")
        assert response.status_code == 200

        response = client.get("/openapi.json")
        assert response.status_code == 200
        assert "openapi" in response.json()
