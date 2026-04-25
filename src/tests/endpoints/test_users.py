from fastapi.testclient import TestClient

_USER = {"name": "Test User", "email": "test@example.com", "password": "password123"}


def _register_and_login(client: TestClient) -> tuple[dict, str]:
    body = client.post("/api/auth/register", json=_USER).json()
    token = client.post(
        "/api/auth/login", json={"email": _USER["email"], "password": _USER["password"]}
    ).json()["access_token"]
    return body, token


def test_get_user_by_id(client: TestClient):
    user, token = _register_and_login(client)
    response = client.get(
        f"/api/users/{user['id']}", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["id"] == user["id"]


def test_get_user_by_id_not_found(client: TestClient):
    _, token = _register_and_login(client)
    response = client.get(
        "/api/users/99999", headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 404


def test_get_user_by_email(client: TestClient):
    user, token = _register_and_login(client)
    response = client.get(
        f"/api/users?email={user['email']}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    assert response.json()["email"] == user["email"]


def test_get_user_by_email_not_found(client: TestClient):
    _, token = _register_and_login(client)
    response = client.get(
        "/api/users?email=notfound@example.com",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 404
