from uuid import UUID

from pydantic import BaseModel

from todo_rpg.presentation.api.schemas.shared import ShortText


class UserRankSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str


class UserRankSchemaCreate(BaseModel):
    title: ShortText


class UserRankSchemaUpdate(BaseModel):
    title: ShortText | None
