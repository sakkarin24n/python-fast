from fastapi import APIRouter, Depends, HTTPException, status

from app.crud import comment as comment_crud
from app.crud import post as post_crud
from app.dependencies import DbSession, get_current_user
from app.schemas.comment import CommentCreate, CommentDetail, CommentRead
from app.services.comment_service import create_comment_for_post

router = APIRouter(prefix="/posts/{post_id}/comments", tags=["comments"])


@router.get("", response_model=list[CommentDetail])
async def list_comments(post_id: int, db: DbSession):
    post = await post_crud.get_post_by_id(db, post_id)
    if post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="post not found")
    return await comment_crud.list_comments_by_post(db, post_id)


@router.post("", response_model=CommentRead, status_code=status.HTTP_201_CREATED)
async def create_comment(
    post_id: int,
    payload: CommentCreate,
    db: DbSession,
    current_user=Depends(get_current_user),
):
    return await create_comment_for_post(
        db,
        content=payload.content,
        post_id=post_id,
        current_user=current_user,
    )
