from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.domain import Shop


class ShopRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_shop_listings_by_user_id(
        self, user_id: UUID, limit: int, offset: int
    ) -> Sequence[Shop]:
        stmt = (
            select(Shop)
            .where(Shop.user_id == user_id)
            .limit(limit)
            .offset(offset)
        )
        shop_listings = await self._session.scalars(stmt)
        return shop_listings.all()

    async def get_shop_listing_by_id(self, shop_listing_id: UUID) -> Shop | None:
        stmt = (
            select(Shop)
            .where(Shop.id == shop_listing_id)
            .with_for_update()
        )
        shop_listing = await self._session.scalar(stmt)
        return shop_listing

    async def get_shop_listing_by_item_id(self, item_id: UUID) -> Shop | None:
        stmt = (
            select(Shop)
            .where(Shop.item_id == item_id)
            .with_for_update()
        )
        shop_listing = await self._session.scalar(stmt)
        return shop_listing

    async def delete(self, shop_listing: Shop) -> None:
        await self._session.delete(shop_listing)
