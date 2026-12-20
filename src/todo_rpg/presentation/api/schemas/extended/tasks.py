from datetime import datetime
from uuid import UUID

from pydantic import BaseModel

from todo_rpg.domain.enums import (
    TaskDifficulty,
    TaskPriority,
    TaskRepeatFrequency,
    TaskType,
)
from todo_rpg.presentation.api.schemas.common.items import ItemSchemaRead
from todo_rpg.presentation.api.schemas.common.skills import SkillSchemaRead
from todo_rpg.presentation.api.schemas.common.users import UserSchemaRead


class TaskWithSkillsAndItemsSchemaRead(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    category_id: UUID | None
    repeat_limit: int | None
    repeat_frequency: TaskRepeatFrequency | None
    deadline: datetime | None
    last_completed_at: datetime | None
    created_at: datetime
    type: TaskType | None
    difficulty: TaskDifficulty | None
    priority: TaskPriority | None
    custom_xp_reward: int | None
    custom_gold_reward: int | None
    deleted: bool
    deleted_at: datetime | None

    skills: list[SkillSchemaRead] = []
    items: list[ItemSchemaRead] = []


class TaskWithUserAndSkillsSchema(BaseModel):
    id: UUID
    title: str
    description: str | None
    category_id: UUID | None
    xp: int
    gold: int
    repeat_limit: int | None
    repeat_frequency: TaskRepeatFrequency | None
    deadline: datetime | None

    user: UserSchemaRead
    skills: list[SkillSchemaRead]
