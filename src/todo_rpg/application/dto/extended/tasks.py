from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from todo_rpg.application.dto.common.items import ItemDTO
from todo_rpg.application.dto.common.skills import SkillDTO
from todo_rpg.application.dto.common.users import UserDTO
from todo_rpg.domain.enums.task_types import (
    TaskDifficulty,
    TaskPriority,
    TaskRepeatFrequency,
    TaskType,
)


@dataclass(slots=True)
class TaskWithUserAndSkillsDTO:
    id: UUID
    title: str
    description: str | None
    category_id: UUID | None
    xp: int
    gold: int
    repeat_limit: int | None
    repeat_frequency: TaskRepeatFrequency | None
    deadline: datetime | None

    user: UserDTO
    skills: list[SkillDTO]


@dataclass(slots=True)
class TaskWithSkillsAndItemsDTO:
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    category_id: UUID | None
    repeat_limit: int | None
    repeat_frequency: TaskRepeatFrequency | None
    deadline: datetime | None
    created_at: datetime
    last_completed_at: datetime | None
    type: TaskType | None
    difficulty: TaskDifficulty | None
    priority: TaskPriority | None
    custom_xp_reward: int | None
    custom_gold_reward: int | None
    deleted: bool
    deleted_at: datetime | None

    skills: list[SkillDTO]
    items: list[ItemDTO]
