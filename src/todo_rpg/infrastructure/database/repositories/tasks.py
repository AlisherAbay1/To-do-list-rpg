from collections.abc import Sequence
from datetime import UTC, datetime, timedelta
from uuid import UUID

from sqlalchemy import and_, delete, desc, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.application.dto import TaskFilterParamsDTO, TaskSortParamsDTO
from todo_rpg.domain import Task
from todo_rpg.domain.enums import TaskRepeatFrequency
from todo_rpg.infrastructure.database.models import TasksToItems, TasksToSkills


class TaskRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_all_tasks(
        self,
        filters: TaskFilterParamsDTO,
        sorting: TaskSortParamsDTO,
        limit: int,
        offset: int,
    ) -> Sequence[Task]:
        stmt = (
            select(Task)
            .limit(limit)
            .offset(offset)
        )
        if filters.type is not None:
            stmt = stmt.where(Task.type == filters.type)
        if filters.priority is not None:
            stmt = stmt.where(Task.priority == filters.priority)
        if filters.difficulty is not None:
            stmt = stmt.where(Task.difficulty == filters.difficulty)
        if filters.repeat_frequency is not None:
            stmt = stmt.where(Task.repeat_frequency == filters.repeat_frequency)
        if filters.deleted is not None:
            stmt = stmt.where(Task.deleted == filters.deleted)

        if sorting.sort_order == "asc":
            if sorting.sort_by == "difficulty":
                stmt = stmt.order_by(Task.difficulty)
            if sorting.sort_by == "priority":
                stmt = stmt.order_by(Task.priority)
            if sorting.sort_by == "deadline":
                stmt = stmt.order_by(Task.deadline)
            if sorting.sort_by == "created_at":
                stmt = stmt.order_by(Task.created_at)
        if sorting.sort_order == "desc":
            if sorting.sort_by == "difficulty":
                stmt = stmt.order_by(desc(Task.difficulty))
            if sorting.sort_by == "priority":
                stmt = stmt.order_by(desc(Task.priority))
            if sorting.sort_by == "deadline":
                stmt = stmt.order_by(desc(Task.deadline))
            if sorting.sort_by == "created_at":
                stmt = stmt.order_by(desc(Task.created_at))

        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_deleted_tasks_by_user_id(self, user_id: UUID) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(Task.user_id == user_id, Task.deleted == True)
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_overdue_tasks_by_user_id(self, user_id: UUID) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(
                Task.user_id == user_id,
                Task.deadline < datetime.now(tz=UTC),
                Task.deleted == False,
            )
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_tasks_by_user_id(
        self, user_id: UUID, limit: int, offset: int
    ) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(Task.user_id == user_id)
            .limit(limit)
            .offset(offset)
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_task_by_id(self, task_id: UUID, user_id: UUID) -> Task | None:
        stmt = (
            select(Task)
            .where(Task.id == task_id, Task.user_id == user_id)
            .with_for_update()
        )
        task = await self._session.scalar(stmt)
        return task

    async def get_daily_tasks_by_user_id(self, user_id: UUID) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(
                and_(
                    Task.user_id == user_id,
                    Task.repeat_frequency == TaskRepeatFrequency.DAILY,
                    Task.deleted == False,
                )
            )
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_todays_deadline_tasks_by_user_id(
        self, user_id: UUID
    ) -> Sequence[Task]:
        today = datetime.now(tz=UTC).replace(hour=0, minute=0, second=0, microsecond=0)
        next_day = today + timedelta(days=1)
        stmt = (
            select(Task)
            .where(
                and_(
                    Task.user_id == user_id,
                    Task.deadline >= today,
                    Task.deadline < next_day,
                    Task.deleted == False,
                )
            )
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_tasks_by_category_id(
        self, task_category: UUID, user_id: UUID
    ) -> Sequence[Task]:
        stmt = (
            select(Task)
            .where(Task.category_id == task_category, Task.user_id == user_id)
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def get_tasks_by_skill_id(
        self, skill_id: UUID, user_id: UUID
    ) -> Sequence[Task]:
        stmt = (
            select(Task)
            .join(TasksToSkills, TasksToSkills.task_id == Task.id)
            .where(TasksToSkills.skill_id == skill_id, Task.user_id == user_id)
        )
        tasks = await self._session.scalars(stmt)
        return tasks.all()

    async def delete_all_tasks_deleted_more_than_year_ago(self) -> None:
        year_ago = datetime.now(tz=UTC) - timedelta(days=365)
        stmt = (
            delete(Task)
            .where(Task.deleted_at < year_ago)
        )
        await self._session.execute(stmt)

    async def get_amount_of_overdue_tasks(self, user_id: UUID) -> int | None:
        stmt = (
            select(func.count())
            .select_from(Task)
            .where(
                and_(
                    Task.user_id == user_id,
                    Task.deadline < datetime.now(tz=UTC),
                    Task.deleted == False,
                )
            )
        )
        amount = await self._session.scalar(stmt)
        return amount

    def add_related_skills(self, task_id: UUID, skill_ids: Sequence[UUID]) -> None:
        for skill_id in skill_ids:
            task_to_skill = TasksToSkills(task_id=task_id, skill_id=skill_id)
            self._session.add(task_to_skill)

    def add_related_items(self, task_id: UUID, item_ids: Sequence[UUID]) -> None:
        for item_id in item_ids:
            task_to_item = TasksToItems(task_id=task_id, item_id=item_id)
            self._session.add(task_to_item)
