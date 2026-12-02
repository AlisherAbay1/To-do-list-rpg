from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from todo_rpg.application.dto.common import TaskDTO


@dataclass(slots=True)
class SkillWithTasksAndNextLvlXpDTO:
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

    tasks: list[TaskDTO]
