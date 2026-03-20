import pytest


@pytest.mark.asyncio
async def test_create_and_list_comments(client, auth_headers):
    create_post_response = await client.post(
        "/api/v1/posts",
        headers=auth_headers,
        json={"title": "Post with comments", "content": "Body"},
    )
    post_id = create_post_response.json()["id"]

    comment_response = await client.post(
        f"/api/v1/posts/{post_id}/comments",
        headers=auth_headers,
        json={"content": "Nice article"},
    )
    assert comment_response.status_code == 201
    assert comment_response.json()["post_id"] == post_id

    list_response = await client.get(f"/api/v1/posts/{post_id}/comments")
    assert list_response.status_code == 200
    assert len(list_response.json()) == 1
    assert list_response.json()[0]["content"] == "Nice article"
