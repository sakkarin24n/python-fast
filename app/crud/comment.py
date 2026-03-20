from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.comment import Comment


async def list_comments_by_post(db: AsyncSession, post_id: int) -> list[Comment]:
    result = await db.execute(
        select(Comment)
        .options(selectinload(Comment.user))
        .where(Comment.post_id == post_id)
        .order_by(Comment.id.asc())
    )
    return list(result.scalars().all())


async def create_comment(
    db: AsyncSession,
    *,
    content: str,
    post_id: int,
    user_id: int,
) -> Comment:
    comment = Comment(content=content, post_id=post_id, user_id=user_id)
    db.add(comment)
    await db.commit()
    await db.refresh(comment)
    return comment
