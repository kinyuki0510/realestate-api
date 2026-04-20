from fastapi.testclient import TestClient

_USER = {"name": "Test User", "email": "test@example.com", "password": "password123"}


def test_register(client: TestClient):
    response = client.post("/api/auth/register", json=_USER)
    assert response.status_code == 201
    body = response.json()
    assert body["name"] == _USER["name"]
    assert body["email"] == _USER["email"]
    assert "id" in body
    assert "password" not in body


def test_register_duplicate_email(client: TestClient):
    client.post("/api/auth/register", json=_USER)
    response = client.post("/api/auth/register", json=_USER)
    assert response.status_code == 409


def test_login(client: TestClient):
    client.post("/api/auth/register", json=_USER)
    response = client.post(
        "/api/auth/login", json={"email": _USER["email"], "password": _USER["password"]}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()


def test_login_wrong_password(client: TestClient):
    client.post("/api/auth/register", json=_USER)
    response = client.post(
        "/api/auth/login", json={"email": _USER["email"], "password": "wrongpassword"}
    )
    assert response.status_code == 401
