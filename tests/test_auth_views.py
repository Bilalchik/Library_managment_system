import pytest


@pytest.mark.django_db
def test_register_user(api_client):
    payload = {
        "email": "newuser@example.com",
        "password": "StrongPass123!",
        "first_name": "New",
        "last_name": "User",
    }

    response = api_client.post("/api/v1/auth/register/", payload, format="json")

    assert response.status_code == 201
    assert response.data["email"] == payload["email"]


@pytest.mark.django_db
def test_get_jwt_token_pair(api_client, user):
    payload = {
        "email": user.email,
        "password": "StrongPass123!",
    }

    response = api_client.post("/api/v1/auth/token/", payload, format="json")

    assert response.status_code == 200
    assert "access" in response.data
    assert "refresh" in response.data


@pytest.mark.django_db
def test_logout_blacklists_refresh_token(api_client, user, auth_client):
    token_response = api_client.post(
        "/api/v1/auth/token/",
        {"email": user.email, "password": "StrongPass123!"},
        format="json",
    )
    refresh = token_response.data["refresh"]

    response = auth_client.post("/api/v1/auth/logout/", {"refresh": refresh}, format="json")

    assert response.status_code == 205
