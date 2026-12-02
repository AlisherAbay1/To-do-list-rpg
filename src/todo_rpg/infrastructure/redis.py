import time
from secrets import token_urlsafe
from uuid import UUID

from redis.asyncio import Redis, WatchError

from todo_rpg.application.exceptions import UnableToDeleteUserSessionsError
from todo_rpg.application.interfaces.session_interface import SessionRepositoryProtocol
from todo_rpg.infrastructure.config import SessionConfig
from todo_rpg.infrastructure.exceptions import SessionWithoutTTLError

MAX_USER_SESSION_DELETE_ATTEMPTS = 3


class RedisSessionRepository(SessionRepositoryProtocol):
    __slots__ = ("_session",)

    def __init__(self, session: Redis, config: SessionConfig):
        self._session = session
        self._config = config

    async def create_session(self, user_id: UUID) -> str:
        session_token = token_urlsafe(32)
        now = time.time()
        user_sessions = self._user_sessions_key(user_id)
        async with self._session.pipeline(transaction=True) as transaction:
            transaction.setex(
                self._session_key(session_token), self._config.max_age, str(user_id)
            )
            transaction.zremrangebyscore(user_sessions, 0, now)
            transaction.zadd(user_sessions, {session_token: now + self._config.max_age})
            transaction.expire(user_sessions, self._config.max_age)
            await transaction.execute()
        return session_token

    async def extend_token_time(self, session_token: str) -> bool:
        user_id = await self.get_user_id_by_session_token(session_token)
        if user_id is None:
            return False
        now = time.time()
        user_sessions = self._user_sessions_key(user_id)
        async with self._session.pipeline(transaction=True) as transaction:
            transaction.expire(self._session_key(session_token), self._config.max_age)
            transaction.zadd(
                user_sessions, {session_token: now + self._config.max_age}, xx=True
            )
            transaction.expire(user_sessions, self._config.max_age)
            session_extended, *_ = await transaction.execute()
        return session_extended

    async def delete_session(self, session_token: str) -> bool:
        user_id = await self.get_user_id_by_session_token(session_token)
        if user_id is None:
            return False
        async with self._session.pipeline(transaction=True) as transaction:
            transaction.delete(self._session_key(session_token))
            transaction.zrem(self._user_sessions_key(user_id), session_token)
            deleted_sessions_amount, *_ = await transaction.execute()
        return bool(deleted_sessions_amount)

    async def delete_all_user_sessions(self, user_id: UUID) -> None:
        user_sessions_key = self._user_sessions_key(user_id)
        for _ in range(MAX_USER_SESSION_DELETE_ATTEMPTS):
            async with self._session.pipeline(transaction=True) as transaction:
                try:
                    await transaction.watch(user_sessions_key)
                    session_tokens = await transaction.zrange(user_sessions_key, 0, -1)
                    transaction.multi()
                    if session_tokens:
                        transaction.delete(
                            *(
                                self._session_key(session_token)
                                for session_token in session_tokens
                            )
                        )
                    transaction.delete(user_sessions_key)
                    await transaction.execute()
                    return
                except WatchError:
                    continue
        raise UnableToDeleteUserSessionsError()

    async def get_user_id_by_session_token(self, session_token: str) -> UUID | None:
        user_id = await self._session.get(self._session_key(session_token))
        if user_id is None:
            return None
        return UUID(user_id)

    async def get_session_time(self, session_token: str) -> int | None:
        session_ttl = await self._session.ttl(self._session_key(session_token))
        if session_ttl == -1:
            raise SessionWithoutTTLError(f"Session {session_token[:8]} has no TTL")
        if session_ttl == -2:
            return None
        return session_ttl

    @staticmethod
    def _session_key(session_token: str) -> str:
        return f"session:{session_token}"

    @staticmethod
    def _user_sessions_key(user_id: UUID) -> str:
        return f"user_sessions:{user_id}"
