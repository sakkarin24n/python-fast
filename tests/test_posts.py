import pytest


@pytest.mark.asyncio
async def test_create_and_list_posts(client, auth_headers):
    create_response = await client.post(
        "/api/v1/posts",
        headers=auth_headers,
        json={"title": "First Post", "content": "Hello Async FastAPI"},
    )
    assert create_response.status_code == 201
    post_id = create_response.json()["id"]

    get_response = await client.get(f"/api/v1/posts/{post_id}")
    assert get_response.status_code == 200
    assert get_response.json()["title"] == "First Post"

    list_response = await client.get("/api/v1/posts")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1


@pytest.mark.asyncio
async def test_patch_and_delete_post(client, auth_headers):
    create_response = await client.post(
        "/api/v1/posts",
        headers=auth_headers,
        json={"title": "Draft", "content": "Initial content"},
    )
    post_id = create_response.json()["id"]

    patch_response = await client.patch(
        f"/api/v1/posts/{post_id}",
        headers=auth_headers,
        json={"title": "Published"},
    )
    assert patch_response.status_code == 200
    assert patch_response.json()["title"] == "Published"

    delete_response = await client.delete(f"/api/v1/posts/{post_id}", headers=auth_headers)
    assert delete_response.status_code == 204
