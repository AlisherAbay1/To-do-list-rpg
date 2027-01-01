from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.domain import TaskCategory


class TaskCategoriesRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def get_all_task_categories(
        self, limit: int, offset: int
    ) -> Sequence[TaskCategory]:
        stmt = (
            select(TaskCategory)
            .limit(limit)
            .offset(offset)
        )
        task_categories = await self._session.scalars(stmt)
        return task_categories.all()

    async def get_current_user_task_categories(
        self, user_id: UUID
    ) -> Sequence[TaskCategory]:
        stmt = (
            select(TaskCategory)
            .where(TaskCategory.user_id == user_id)
        )
        task_categories = await self._session.scalars(stmt)
        return task_categories.all()

    async def get_task_category_by_id(
        self, task_category_id: UUID
    ) -> TaskCategory | None:
        stmt = (
            select(TaskCategory)
            .where(TaskCategory.id == task_category_id)
            .with_for_update()
        )
        task_category = await self._session.scalar(stmt)
        return task_category

    async def delete_current_user_task_category_by_id(
        self, task_category_id: UUID, user_id: UUID
    ) -> None:
        stmt = (
            delete(TaskCategory)
            .where(TaskCategory.id == task_category_id, TaskCategory.user_id == user_id)
        )
        await self._session.execute(stmt)
