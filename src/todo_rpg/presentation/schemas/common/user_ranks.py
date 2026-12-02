from uuid import UUID

from pydantic import BaseModel


class UserRankSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str


class UserRankSchemaCreate(BaseModel):
    title: str


class UserRankSchemaUpdate(BaseModel):
    title: str | None
