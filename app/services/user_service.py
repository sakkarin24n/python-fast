from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud import user as user_crud
from app.models.user import User
from app.schemas.user import UserPatch, UserReplace
from app.security import hash_password


async def register_user(db: AsyncSession, *, name: str, email: str, password: str) -> User:
    existing = await user_crud.get_user_by_email(db, email)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="email already exists",
        )
    return await user_crud.create_user(
        db,
        name=name,
        email=email,
        hashed_password=hash_password(password),
    )


async def replace_user(db: AsyncSession, *, user: User, payload: UserReplace) -> User:
    user.name = payload.name
    user.email = payload.email
    user.is_active = payload.is_active
    user.role = payload.role
    await db.commit()
    await db.refresh(user)
    return user


async def patch_user(db: AsyncSession, *, user: User, payload: UserPatch) -> User:
    data = payload.model_dump(exclude_unset=True)

    if "name" in data:
        user.name = data["name"]
    if "email" in data:
        existing = await user_crud.get_user_by_email(db, data["email"])
        if existing and existing.id != user.id:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="email already exists",
            )
        user.email = data["email"]
    if "password" in data:
        user.hashed_password = hash_password(data["password"])
    if "is_active" in data:
        user.is_active = data["is_active"]
    if "role" in data:
        user.role = data["role"]

    await db.commit()
    await db.refresh(user)
    return user
