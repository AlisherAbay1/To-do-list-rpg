from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from todo_rpg.presentation.api.schemas.shared import ShortText


class ItemSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    deleted: bool
    deleted_at: datetime | None


class ItemSchemaCreate(BaseModel):
    title: ShortText
    description: str | None = None


class ItemSchemaUpdate(BaseModel):
    title: ShortText | None = None
    description: str | None = None
