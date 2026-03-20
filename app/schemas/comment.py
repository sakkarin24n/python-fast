from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.user import UserMini


class CommentCreate(BaseModel):
    content: str = Field(min_length=1)


class CommentRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    content: str
    post_id: int
    user_id: int
    created_at: datetime


class CommentDetail(CommentRead):
    user: UserMini
