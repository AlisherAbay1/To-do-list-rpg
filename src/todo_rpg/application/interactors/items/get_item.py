from uuid import UUID

from todo_rpg.application.dto import ItemDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ItemNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import ItemMapper


class GetItemInteractor:
    def __init__(
        self,
        repo: ItemRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.repo = repo
        self.user_repo = user_repo
        self.id_provider = id_provider

    async def __call__(self, item_id: UUID) -> ItemDTO:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()

        item = await self.repo.get_item_by_id(item_id)
        if item is None:
            raise ItemNotFoundError()
        dto = ItemMapper.to_dto(item)
        return dto
