import pytest


@pytest.mark.asyncio
async def test_register_and_login(client):
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "name": "Ann",
            "email": "ann@example.com",
            "password": "secret123",
        },
    )
    assert register_response.status_code == 201
    assert register_response.json()["email"] == "ann@example.com"

    login_response = await client.post(
        "/api/v1/auth/login",
        json={
            "email": "ann@example.com",
            "password": "secret123",
        },
    )
    assert login_response.status_code == 200
    assert login_response.json()["token_type"] == "bearer"
