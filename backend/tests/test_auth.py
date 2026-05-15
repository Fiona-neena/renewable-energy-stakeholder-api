from fastapi.testclient import TestClient


def test_user_can_register_and_fetch_profile(client: TestClient) -> None:
    register_response = client.post(
        "/api/v1/auth/register",
        json={
            "email": "user@renewablehub.com",
            "full_name": "Ama Mensah",
            "password": "Stakeholder123!",
        },
    )

    assert register_response.status_code == 201
    assert register_response.json()["email"] == "user@renewablehub.com"

    token_response = client.post(
        "/api/v1/auth/token",
        data={"username": "user@renewablehub.com", "password": "Stakeholder123!"},
    )

    assert token_response.status_code == 200
    token = token_response.json()["access_token"]

    profile_response = client.get(
        "/api/v1/auth/me",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert profile_response.status_code == 200
    assert profile_response.json()["full_name"] == "Ama Mensah"


def test_invalid_login_is_rejected(client: TestClient) -> None:
    client.post(
        "/api/v1/auth/register",
        json={
            "email": "user@renewablehub.com",
            "full_name": "Ama Mensah",
            "password": "Stakeholder123!",
        },
    )

    token_response = client.post(
        "/api/v1/auth/token",
        data={"username": "user@renewablehub.com", "password": "wrong-password"},
    )

    assert token_response.status_code == 401
