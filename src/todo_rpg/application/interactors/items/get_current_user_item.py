from uuid import UUID

from todo_rpg.application.dto import ItemWithRequirementsDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ItemNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
)
from todo_rpg.application.mappers import ItemExtendedMapper


class GetCurrentUserItemInteractor:
    def __init__(
        self, repo: ItemRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, item_id: UUID) -> ItemWithRequirementsDTO:
        user_id = await self.id_provider.get_current_user_id()
        item = await self.repo.get_item_by_id(item_id)
        if item is None:
            raise ItemNotFoundError()
        if item.user_id != user_id:
            raise AccessDeniedError()
        dto = ItemExtendedMapper.to_dto_with_requirements(item)
        return dto
