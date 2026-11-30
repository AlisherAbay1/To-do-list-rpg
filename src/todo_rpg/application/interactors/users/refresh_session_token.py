from todo_rpg.application.exceptions import SessionNotFoundError
from todo_rpg.application.interfaces import SessionRepositoryProtocol


class RefreshSessionTokenInteractor:
    def __init__(self, session_repo: SessionRepositoryProtocol) -> None:
        self.session_repo = session_repo

    async def __call__(self, session_token: str | None) -> None:
        if session_token is None:
            raise SessionNotFoundError()
        is_extended = await self.session_repo.extend_token_time(session_token)
        if is_extended is False:
            raise SessionNotFoundError()
