import pytest
import redis
from fastapi.testclient import TestClient
from app.main import app
from app.settings.config import settings


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c


@pytest.fixture(autouse=True)
def clear_redis():
    """
    Clear Redis before each test to ensure isolation.
    """
    r = redis.Redis(
        host=settings.redis_host,
        port=settings.redis_port,
        db=settings.redis_db,
        decode_responses=True,
    )
    r.flushdb()
    r.close()


def test_create_address_success(client):
    """Тест успешного создания записи."""
    payload = {"phone": "+79991234567", "address": "Moscow City, Tower A"}
    response = client.post("/address", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["phone"] == "+79991234567"
    assert data["address"] == "Moscow City, Tower A"


def test_create_address_duplicate(client):
    """Тест попытки создания дубликата записи."""
    payload = {"phone": "+79991234567", "address": "Moscow City"}
    # First create
    client.post("/address", json=payload)
    # Second create -> 409
    response = client.post("/address", json=payload)
    assert response.status_code == 409


def test_get_address_success(client):
    """Тест успешного получения записи."""
    # Setup
    payload = {"phone": "+79991234567", "address": "Moscow City"}
    client.post("/address", json=payload)

    # Get
    response = client.get("/address", params={"phone": "+79991234567"})
    assert response.status_code == 200
    assert response.json()["address"] == "Moscow City"


def test_get_address_not_found(client):
    """Тест получения несуществующей записи."""
    response = client.get("/address", params={"phone": "+79998887766"})
    assert response.status_code == 404


def test_update_address_success(client):
    """Тест успешного обновления записи."""
    # Setup
    client.post("/address", json={"phone": "+79991234567", "address": "Old Address"})

    # Update
    response = client.put(
        "/address", params={"phone": "+79991234567"}, json={"address": "New Address"}
    )
    assert response.status_code == 200
    assert response.json()["address"] == "New Address"

    # Verify Get
    get_response = client.get("/address", params={"phone": "+79991234567"})
    assert get_response.json()["address"] == "New Address"


def test_update_address_not_found(client):
    """Тест обновления несуществующей записи."""
    response = client.put(
        "/address", params={"phone": "+79991234567"}, json={"address": "New Address"}
    )
    assert response.status_code == 404


def test_delete_address_success(client):
    """Тест успешного удаления записи."""
    # Setup
    client.post("/address", json={"phone": "+79991234567", "address": "Address"})

    # Delete
    response = client.delete("/address", params={"phone": "+79991234567"})
    assert response.status_code == 204

    # Verify it's gone
    get_response = client.get("/address", params={"phone": "+79991234567"})
    assert get_response.status_code == 404


def test_delete_address_not_found(client):
    """Тест удаления несуществующей записи."""
    response = client.delete("/address", params={"phone": "+79991234567"})
    assert response.status_code == 404


def test_invalid_phone_format(client):
    """Тест создания записи с неверным форматом телефона."""
    # Test internal validation via API (POST)
    response = client.post("/address", json={"phone": "123", "address": "Address"})
    assert response.status_code == 422  # Pydantic validation error


def test_invalid_phone_format_get(client):
    """Тест получения записи с неверным форматом телефона."""
    # GET with invalid query phone
    response = client.get("/address", params={"phone": "invalid-phone"})
    assert response.status_code == 400


def test_phone_too_long(client):
    """Тест превышения длины телефона."""
    # Check max_length constraint (50)
    long_phone = "1" * 51
    response = client.get("/address", params={"phone": long_phone})
    assert response.status_code == 422
