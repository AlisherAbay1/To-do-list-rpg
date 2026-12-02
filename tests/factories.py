from datetime import UTC, datetime
from uuid import UUID

from uuid6 import uuid7

from todo_rpg.domain import Task
from todo_rpg.domain.enums import (
    TaskDifficulty,
    TaskPriority,
    TaskRepeatFrequency,
    TaskType,
)


def make_task(
    user_id: UUID | None = None,
    title: str = "Test task",
    description: str | None = None,
    category_id: UUID | None = None,
    repeat_limit: int | None = None,
    repeat_frequency: TaskRepeatFrequency | None = None,
    deadline: datetime | None = None,
    last_completed_at: datetime | None = None,
    created_at: datetime | None = None,
    type: TaskType = TaskType.AUTO,
    difficulty: TaskDifficulty | None = None,
    priority: TaskPriority | None = None,
    custom_xp_reward: int | None = None,
    custom_gold_reward: int | None = None,
    deleted: bool = False,
    deleted_at: datetime | None = None,
) -> Task:
    return Task(
        user_id=user_id or uuid7(),
        title=title,
        description=description,
        category_id=category_id,
        repeat_limit=repeat_limit,
        repeat_frequency=repeat_frequency,
        deadline=deadline,
        last_completed_at=last_completed_at,
        created_at=created_at or datetime.now(tz=UTC),
        type=type,
        difficulty=difficulty,
        priority=priority,
        custom_xp_reward=custom_xp_reward,
        custom_gold_reward=custom_gold_reward,
        deleted=deleted,
        deleted_at=deleted_at,
    )
