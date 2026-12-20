from todo_rpg.application.dto import InventoryShortDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    InventoryRepositoryProtocol,
)
from todo_rpg.application.mappers import InventoryMapper


class GetCurrentUserInventoryItemsInteractor:
    def __init__(
        self, repo: InventoryRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[InventoryShortDTO]:
        user_id = await self.id_provider.get_current_user_id()
        inventory_items = await self.repo.get_inventory_items_by_user_id(
            user_id, limit, offset
        )
        dtos = InventoryMapper.to_short_list_dto(inventory_items)
        return dtos
