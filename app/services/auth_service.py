from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.crud.user import get_user_by_email
from app.security import create_access_token, verify_password


async def login_user(db: AsyncSession, *, email: str, password: str) -> dict[str, str]:
    user = await get_user_by_email(db, email)
    if not user or not verify_password(password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="invalid credentials",
        )

    return {
        "access_token": create_access_token(str(user.id)),
        "token_type": "bearer",
    }
