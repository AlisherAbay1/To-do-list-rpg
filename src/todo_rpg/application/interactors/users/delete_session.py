from todo_rpg.application.exceptions import SessionNotFoundError
from todo_rpg.application.interfaces import SessionRepositoryProtocol


class DeleteSessionInteractor:
    def __init__(self, session_repo: SessionRepositoryProtocol) -> None:
        self.session_repo = session_repo

    async def __call__(self, session_token: str) -> None:
        is_deleted = await self.session_repo.delete_session(session_token)
        if is_deleted is False:
            raise SessionNotFoundError()
