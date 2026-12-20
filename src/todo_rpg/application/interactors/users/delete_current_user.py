from todo_rpg.application.exceptions import (
    UnableToDeleteUserSessionsError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    SessionRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)


class DeleteCurrentUserInteractor:
    def __init__(
        self,
        repo: UserRepositoryProtocol,
        session_repo: SessionRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.session_repo = session_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self) -> None:
        user_id = await self.id_provider.get_current_user_id()
        await self.repo.delete(user_id)
        await self.uow.commit()
        try:
            await self.session_repo.delete_all_user_sessions(user_id)
        except UnableToDeleteUserSessionsError:
            # TODO: log
            pass
