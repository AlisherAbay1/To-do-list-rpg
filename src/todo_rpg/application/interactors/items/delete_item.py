from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)


class DeleteItemInteractor:
    def __init__(
        self,
        repo: ItemRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.user_repo = user_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, item_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()

        await self.repo.delete(item_id)
        await self.uow.commit()
