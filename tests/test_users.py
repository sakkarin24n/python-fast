import pytest


@pytest.mark.asyncio
async def test_read_current_user(client, auth_headers):
    response = await client.get("/api/v1/users/me", headers=auth_headers)
    assert response.status_code == 200
    assert response.json()["email"] == "tester@example.com"


@pytest.mark.asyncio
async def test_patch_current_user(client, auth_headers):
    me_response = await client.get("/api/v1/users/me", headers=auth_headers)
    user_id = me_response.json()["id"]

    patch_response = await client.patch(
        f"/api/v1/users/{user_id}",
        headers=auth_headers,
        json={"name": "Tester Updated"},
    )
    assert patch_response.status_code == 200
    assert patch_response.json()["name"] == "Tester Updated"
