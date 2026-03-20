from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.post import Post


async def get_post_by_id(db: AsyncSession, post_id: int) -> Post | None:
    result = await db.execute(select(Post).where(Post.id == post_id))
    return result.scalar_one_or_none()


async def get_post_detail(db: AsyncSession, post_id: int) -> Post | None:
    result = await db.execute(
        select(Post)
        .options(selectinload(Post.owner), selectinload(Post.comments))
        .where(Post.id == post_id)
    )
    return result.scalar_one_or_none()


async def list_posts(
    db: AsyncSession,
    *,
    limit: int = 20,
    offset: int = 0,
    owner_id: int | None = None,
    search: str | None = None,
) -> list[Post]:
    stmt = select(Post).order_by(Post.id.desc()).offset(offset).limit(limit)
    if owner_id is not None:
        stmt = stmt.where(Post.owner_id == owner_id)
    if search:
        stmt = stmt.where(Post.title.ilike(f"%{search}%"))

    result = await db.execute(stmt)
    return list(result.scalars().all())


async def create_post(db: AsyncSession, *, title: str, content: str, owner_id: int) -> Post:
    post = Post(title=title, content=content, owner_id=owner_id)
    db.add(post)
    await db.commit()
    await db.refresh(post)
    return post


async def delete_post(db: AsyncSession, post: Post) -> None:
    await db.delete(post)
    await db.commit()
