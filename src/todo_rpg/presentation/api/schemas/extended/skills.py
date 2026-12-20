from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from todo_rpg.presentation.api.schemas import TaskShortSchema


class SkillWithTasksAndNextLvlXpSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    icon: str | None
    lvl: int
    xp: int
    deleted: bool
    deleted_at: datetime | None

    xp_for_next_lvl: int

    tasks: list[TaskShortSchema]
