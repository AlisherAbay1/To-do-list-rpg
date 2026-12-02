from dataclasses import dataclass, field
from datetime import datetime
from typing import Literal
from uuid import UUID

from todo_rpg.domain.enums import (
    TaskDifficulty,
    TaskPriority,
    TaskRepeatFrequency,
    TaskType,
)
from todo_rpg.domain.sentinel_types import UNSET, Unset


@dataclass(slots=True)
class TaskFilterParamsDTO:
    difficulty: TaskDifficulty | None = None
    priority: TaskPriority | None = None
    type: TaskType | None = None
    repeat_frequency: TaskRepeatFrequency | None = None
    deleted: bool | None = None


@dataclass(slots=True)
class TaskSortParamsDTO:
    sort_by: Literal["difficulty", "priority", "deadline", "created_at"] = "created_at"
    sort_order: Literal["asc", "desc"] = "asc"


@dataclass(slots=True)
class TaskUpdateDTO:
    title: str | Unset = UNSET
    description: str | None | Unset = UNSET
    category_id: UUID | None | Unset = UNSET
    repeat_limit: int | None | Unset = UNSET
    repeat_frequency: TaskRepeatFrequency | None | Unset = UNSET
    deadline: datetime | None | Unset = UNSET
    type: TaskType | Unset = UNSET
    difficulty: TaskDifficulty | None | Unset = UNSET
    priority: TaskPriority | None | Unset = UNSET
    custom_xp_reward: int | None | Unset = UNSET
    custom_gold_reward: int | None | Unset = UNSET
    deleted: bool | Unset = UNSET


@dataclass(slots=True)
class TaskDetailDTO:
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


@dataclass(slots=True)
class TaskDTO:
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


@dataclass(slots=True)
class TaskCreateDTO:
    title: str
    description: str | None
    category_id: UUID | None
    repeat_limit: int | None
    repeat_frequency: TaskRepeatFrequency | None
    deadline: datetime | None
    type: TaskType = TaskType.AUTO
    difficulty: TaskDifficulty | None = None
    priority: TaskPriority | None = None
    custom_xp_reward: int | None = None
    custom_gold_reward: int | None = None

    related_skills: list[UUID] = field(default_factory=list)
    related_items: list[UUID] = field(default_factory=list)


@dataclass(slots=True)
class TaskStatsDTO:
    total_completed: int
    completed_today: int
    completed_this_week: int
    overdue_count: int
