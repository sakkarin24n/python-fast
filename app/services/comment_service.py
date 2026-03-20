from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import comment as comment_crud
from app.crud import post as post_crud
from app.models.comment import Comment
from app.models.user import User


async def create_comment_for_post(
    db: AsyncSession,
    *,
    content: str,
    post_id: int,
    current_user: User,
) -> Comment:
    post = await post_crud.get_post_by_id(db, post_id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")

    return await comment_crud.create_comment(
        db,
        content=content,
        post_id=post_id,
        user_id=current_user.id,
    )
