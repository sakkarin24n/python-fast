from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import post as post_crud
from app.models.post import Post
from app.models.user import User
from app.schemas.post import PostUpdate


async def patch_post(
    db: AsyncSession,
    *,
    post: Post,
    payload: PostUpdate,
    current_user: User,
) -> Post:
    if post.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="forbidden")

    data = payload.model_dump(exclude_unset=True)
    if "title" in data:
        post.title = data["title"]
    if "content" in data:
        post.content = data["content"]

    await db.commit()
    await db.refresh(post)
    return post


async def delete_post(db: AsyncSession, *, post: Post, current_user: User) -> None:
    if post.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="forbidden")
    await post_crud.delete_post(db, post)
