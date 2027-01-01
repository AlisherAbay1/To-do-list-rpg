from collections.abc import Sequence
from datetime import UTC, datetime, timedelta
from uuid import UUID

from sqlalchemy import Select, delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.domain import Skill
from todo_rpg.infrastructure.database.models import TasksToSkills


class SkillRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_all_skills(self, limit: int, offset: int) -> Sequence[Skill]:
        stmt = (
            select(Skill)
            .limit(limit)
            .offset(offset)
        )
        skills = await self._session.scalars(stmt)
        return skills.all()

    async def get_skills_by_user_id(
        self, user_id: UUID, limit: int, offset: int
    ) -> Sequence[Skill]:
        stmt = (
            select(Skill)
            .where(Skill.user_id == user_id)
            .limit(limit)
            .offset(offset)
        )
        skills = await self._session.scalars(stmt)
        return skills.all()

    async def get_skill_by_id(self, skill_id: UUID) -> Skill | None:
        stmt = (
            select(Skill)
            .where(Skill.id == skill_id)
            .with_for_update()
        )
        skill = await self._session.scalar(stmt)
        return skill

    async def delete_all_skills_deleted_more_than_year_ago(self) -> None:
        year_ago = datetime.now(tz=UTC) - timedelta(days=365)
        stmt = (
            delete(Skill)
            .where(Skill.deleted_at < year_ago)
        )
        await self._session.execute(stmt)

    def _get_skills_by_task_id_stmt(
        self, 
        task_id: UUID, 
        user_id: UUID
    ) -> Select[Skill]:
        return (
            select(Skill)
            .join(TasksToSkills, TasksToSkills.skill_id == Skill.id)
            .where(TasksToSkills.task_id == task_id, Skill.user_id == user_id)
        )

    async def get_skills_by_task_id(
        self, task_id: UUID, user_id: UUID
    ) -> Sequence[Skill]:
        stmt = self._get_skills_by_task_id_stmt(task_id, user_id)
        skills = await self._session.scalars(stmt)
        return skills.all()

    async def get_skills_by_task_id_for_update(
        self, task_id: UUID, user_id: UUID
    ) -> Sequence[Skill]:
        stmt = (
            self._get_skills_by_task_id_stmt(task_id, user_id)
            .with_for_update(of=Skill)
        )
        skills = await self._session.scalars(stmt)
        return skills.all()

    async def get_skills_by_lvl_desc_order(self, user_id: UUID) -> Sequence[Skill]:
        stmt = (
            select(Skill)
            .where(Skill.user_id == user_id)
            .order_by(Skill.lvl.desc())
        )
        skills = await self._session.scalars(stmt)
        return skills.all()

    async def filter_owned_skill_ids(
        self, ids: list[UUID], user_id: UUID
    ) -> Sequence[UUID]:
        stmt = (
            select(Skill.id)
            .where(Skill.id.in_(ids), Skill.user_id == user_id)
        )
        skills = await self._session.scalars(stmt)
        return skills.all()
