from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.domain import UserRank


class UserRankRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_ranks_by_user_id(
        self, user_id: UUID, limit: int, offset: int
    ) -> Sequence[UserRank]:
        stmt = (
            select(UserRank)
            .where(UserRank.user_id == user_id)
            .limit(limit)
            .offset(offset)
        )
        user_ranks = await self._session.scalars(stmt)
        return user_ranks.all()

    async def get_rank_by_id(self, rank_id: UUID) -> UserRank | None:
        stmt = (
            select(UserRank)
            .where(UserRank.id == rank_id)
        )
        user_rank = await self._session.scalar(stmt)
        return user_rank
