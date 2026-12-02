from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from todo_rpg.domain.sentinel_types import UNSET, Unset


@dataclass(slots=True)
class ItemDTO:
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    deleted: bool
    deleted_at: datetime | None


@dataclass(slots=True)
class ItemCreateDTO:
    title: str
    description: str | None


@dataclass(slots=True)
class ItemUpdateDTO:
    title: str | Unset = UNSET
    description: str | None | Unset = UNSET
