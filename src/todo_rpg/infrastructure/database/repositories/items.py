from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.domain import Item, ItemRequirement
from todo_rpg.infrastructure.database.models import TasksToItems


class ItemRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_all_items(self, limit: int, offset: int) -> Sequence[Item]:
        stmt = (
            select(Item)
            .limit(limit)
            .offset(offset)
        )
        items = await self._session.scalars(stmt)
        return items.all()

    async def get_items_by_user_id(
        self, user_id: UUID, limit: int, offset: int, include_deleted: bool = False
    ) -> Sequence[Item]:
        stmt = (
            select(Item)
            .where(Item.user_id == user_id)
            .limit(limit)
            .offset(offset)
        )
        if not include_deleted:
            stmt = stmt.where(Item.deleted == False)
        items = await self._session.scalars(stmt)
        return items.all()

    async def get_item_by_id(self, item_id: UUID) -> Item | None:
        stmt = (
            select(Item)
            .where(Item.id == item_id)
            .with_for_update()
        )
        item = await self._session.scalar(stmt)
        return item

    async def get_items_by_task_id(
        self, task_id: UUID, user_id: UUID
    ) -> Sequence[Item]:
        stmt = (
            select(Item)
            .join(TasksToItems, TasksToItems.item_id == Item.id)
            .where(TasksToItems.task_id == task_id, Item.user_id == user_id)
        )
        items = await self._session.scalars(stmt)
        return items.all()

    async def delete_requirement(self, item_id: UUID, skill_id: UUID) -> None:
        stmt = (
            delete(ItemRequirement)
            .where(
                ItemRequirement.item_id == item_id,
                ItemRequirement.skill_id == skill_id,
            )
        )
        await self._session.execute(stmt)

    async def delete(self, item_id: UUID):
        stmt = (
            delete(Item)
            .where(Item.id == item_id)
        )
        await self._session.execute(stmt)

    async def filter_owned_item_ids(
        self, ids: list[UUID], user_id: UUID
    ) -> Sequence[UUID]:
        stmt = (
            select(Item.id)
            .where(Item.id.in_(ids), Item.user_id == user_id)
        )
        items = await self._session.scalars(stmt)
        return items.all()
