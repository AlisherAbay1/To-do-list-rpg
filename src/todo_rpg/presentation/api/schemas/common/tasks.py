from datetime import datetime
from typing import Annotated, Literal
from uuid import UUID

from pydantic import BaseModel, Field

from todo_rpg.domain.enums import (
    TaskDifficulty,
    TaskPriority,
    TaskRepeatFrequency,
    TaskType,
)
from todo_rpg.presentation.api.schemas.shared import MAX_GOLD, MAX_XP, ShortText

MAX_REPEAT_LIMIT = 10_000_000


class TaskSchemaRead(BaseModel):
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


class TaskShortSchema(BaseModel):
    id: UUID
    user_id: UUID
    title: str
    description: str | None
    category_id: UUID | None
    xp: int
    gold: int
    repeat_limit: int | None
    repeat_frequency: TaskRepeatFrequency | None
    deadline: datetime | None


class TaskFilterParams(BaseModel):
    difficulty: TaskDifficulty | None = None
    priority: TaskPriority | None = None
    type: TaskType | None = None
    repeat_frequency: TaskRepeatFrequency | None = None
    deleted: bool | None = None


class TaskSortParams(BaseModel):
    sort_by: Literal["difficulty", "priority", "deadline", "created_at"] = "created_at"
    sort_order: Literal["asc", "desc"] = "asc"


class TaskSchemaCreate(BaseModel):
    title: ShortText
    description: str | None = None
    category_id: UUID | None = None
    repeat_limit: Annotated[int, Field(ge=0, le=MAX_REPEAT_LIMIT)] | None = None
    repeat_frequency: TaskRepeatFrequency | None = None
    deadline: datetime | None = None
    type: TaskType = TaskType.AUTO
    difficulty: TaskDifficulty | None = None
    priority: TaskPriority | None = None
    custom_xp_reward: Annotated[int, Field(ge=0, le=MAX_XP)] | None = None
    custom_gold_reward: Annotated[int, Field(ge=0, le=MAX_GOLD)] | None = None

    related_skills: list[UUID] = []
    related_items: list[UUID] = []


class TaskSchemaUpdate(BaseModel):
    title: ShortText | None = None
    description: str | None = None
    category_id: UUID | None = None
    repeat_limit: Annotated[int, Field(ge=0)] | None = None
    repeat_frequency: TaskRepeatFrequency | None = None
    deadline: datetime | None = None
    type: TaskType | None = None
    difficulty: TaskDifficulty | None = None
    priority: TaskPriority | None = None
    custom_xp_reward: Annotated[int, Field(ge=0, le=MAX_XP)] | None = None
    custom_gold_reward: Annotated[int, Field(ge=0, le=MAX_GOLD)] | None = None
    deleted: bool | None = None
