from uuid import UUID

from fastapi import Request

from todo_rpg.application.exceptions import SessionNotFoundError
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SessionRepositoryProtocol,
)


class CookieIdProvider(IdProviderProtocol):
    def __init__(self, request: Request, session_repo: SessionRepositoryProtocol):
        self._request = request
        self._session_repo = session_repo

    async def get_current_user_id(self) -> UUID:
        session_token = self._request.cookies.get("session_token")
        if session_token is None:
            raise SessionNotFoundError()
        user_id = await self._session_repo.get_user_id_by_session_token(session_token)
        if user_id is None:
            raise SessionNotFoundError()
        return user_id
