from todo_rpg.application.exceptions import (
    SessionNotFoundError,
    UnableToDeleteUserSessionsError,
)
from todo_rpg.application.interfaces import (
    UserRepositoryProtocol,
    UoWProtocol,
    SessionRepositoryProtocol,
)


class DeleteCurrentUserInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo
        self.uow = uow

    async def __call__(self, session_token: str) -> None:
        user_id = await self.session_repo.get_user_id_by_session_token(session_token)
        if user_id is None:
            raise SessionNotFoundError()
        await self.repo.delete(user_id)
        await self.uow.commit()
        try:
            await self.session_repo.delete_all_user_sessions(user_id)
        except UnableToDeleteUserSessionsError:
            # TODO: log
            pass
