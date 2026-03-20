from fastapi import APIRouter, Depends, HTTPException, Response, status

from app.crud import post as post_crud
from app.dependencies import DbSession, get_current_user
from app.schemas.post import PostCreate, PostDetail, PostRead, PostUpdate
from app.services.post_service import delete_post, patch_post

router = APIRouter(prefix="/posts", tags=["posts"])


@router.get("", response_model=list[PostRead])
async def list_posts(
    db: DbSession,
    limit: int = 20,
    offset: int = 0,
    owner_id: int | None = None,
    search: str | None = None,
):
    return await post_crud.list_posts(
        db,
        limit=limit,
        offset=offset,
        owner_id=owner_id,
        search=search,
    )


@router.post("", response_model=PostRead, status_code=status.HTTP_201_CREATED)
async def create_post(
    payload: PostCreate,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    return await post_crud.create_post(
        db,
        title=payload.title,
        content=payload.content,
        owner_id=current_user.id,
    )


@router.get("/{post_id}", response_model=PostRead)
async def get_post(post_id: int, db: DbSession):
    post = await post_crud.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")
    return post


@router.get("/{post_id}/detail", response_model=PostDetail)
async def get_post_detail(post_id: int, db: DbSession):
    post = await post_crud.get_post_detail(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")
    return post


@router.put("/{post_id}", response_model=PostRead)
async def replace_post(
    post_id: int,
    payload: PostCreate,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    post = await post_crud.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")
    if post.owner_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="forbidden")

    post.title = payload.title
    post.content = payload.content
    await db.commit()
    await db.refresh(post)
    return post


@router.patch("/{post_id}", response_model=PostRead)
async def patch_post_route(
    post_id: int,
    payload: PostUpdate,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    post = await post_crud.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")
    return await patch_post(db, post=post, payload=payload, current_user=current_user)


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post_route(
    post_id: int,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    post = await post_crud.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")
    await delete_post(db, post=post, current_user=current_user)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
