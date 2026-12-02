from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ItemSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    deleted: bool
    deleted_at: datetime | None


class ItemSchemaCreate(BaseModel):
    title: str
    description: str | None = None


class ItemSchemaUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
