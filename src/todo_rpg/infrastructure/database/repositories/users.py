from collections.abc import Sequence
from uuid import UUID

from sqlalchemy import exists, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from todo_rpg.application.exceptions import UserNotFoundError
from todo_rpg.domain import User
from todo_rpg.domain.exceptions import EmailAlreadyTakenError, UsernameAlreadyTakenError


class UserRepository:
    __slots__ = ("_session",)

    def __init__(self, session: AsyncSession):
        self._session = session

    async def get_all_users(self, limit: int, offset: int) -> Sequence[User]:
        stmt = (
            select(User)
            .limit(limit)
            .offset(offset)
        )
        users = await self._session.scalars(stmt)
        return users.all()

    async def get_user(self, user_id: UUID) -> User | None:
        stmt = (
            select(User)
            .where(User.id == user_id)
            .with_for_update()
        )
        user = await self._session.scalar(stmt)
        return user

    async def get_user_by_username(self, username: str) -> User | None:
        stmt = (
            select(User)
            .where(User.username == username)
            .with_for_update()
        )
        user = await self._session.scalar(stmt)
        return user

    async def get_user_by_email(self, email: str) -> User | None:
        stmt = (
            select(User)
            .where(User.email == email)
            .with_for_update()
        )
        user = await self._session.scalar(stmt)
        return user

    async def save(self, user: User) -> None:
        self._session.add(user)
        try:
            await self._session.flush()
        except IntegrityError as e:
            if e.orig.sqlstate == "23505":  # 23505 means "this value already exists"
                # e.orig.__cause__.constraint_name is specific to the asyncpg driver
                if e.orig.__cause__.constraint_name == "user_username_key":
                    raise UsernameAlreadyTakenError() from e
                if e.orig.__cause__.constraint_name == "user_email_key":
                    raise EmailAlreadyTakenError() from e
            raise

    async def delete(self, user_id: UUID) -> None:
        user = await self._session.get(User, user_id)
        if not user:
            raise UserNotFoundError()
        await self._session.delete(user)

    async def is_username_taken(self, username: str) -> bool | None:
        stmt = (
            select(
                exists()
                .where(User.username == username)
            )
        )
        does_username_exist = await self._session.scalar(stmt)
        return does_username_exist

    async def is_email_taken(self, email: str) -> bool | None:
        stmt = (
            select(
                exists()
                .where(User.email == email)
            )
        )
        does_email_exist = await self._session.scalar(stmt)
        return does_email_exist
