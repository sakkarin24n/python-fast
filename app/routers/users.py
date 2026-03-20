from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.crud import user as user_crud
from app.dependencies import DbSession, get_current_user, require_admin
from app.schemas.user import UserPatch, UserRead, UserReplace
from app.services.user_service import patch_user, replace_user

router = APIRouter(prefix="/users", tags=["users"])


@router.get("", response_model=list[UserRead])
async def list_users(
    db: DbSession,
    _: object = Depends(require_admin),
    limit: int = 20,
    offset: int = 0,
):
    return await user_crud.list_users(db, limit=limit, offset=offset)


@router.get("/me", response_model=UserRead)
async def get_me(current_user=Depends(get_current_user)):
    return current_user


@router.get("/{user_id}", response_model=UserRead)
async def get_user(user_id: int, db: DbSession, _: object = Depends(require_admin)):
    user = await user_crud.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")
    return user


@router.put("/{user_id}", response_model=UserRead)
async def put_user(
    user_id: int,
    payload: UserReplace,
    db: DbSession,
    _: object = Depends(require_admin),
):
    user = await user_crud.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")
    return await replace_user(db, user=user, payload=payload)


@router.patch("/{user_id}", response_model=UserRead)
async def patch_user_route(
    user_id: int,
    payload: UserPatch,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    user = await user_crud.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")
    if current_user.id != user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="forbidden")
    return await patch_user(db, user=user, payload=payload)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(
    user_id: int,
    db: DbSession,
    _: object = Depends(require_admin),
):
    user = await user_crud.get_user_by_id(db, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="user not found")
    await user_crud.delete_user(db, user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
