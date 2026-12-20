from uuid import UUID

from todo_rpg.application.dto import InventoryShortWithItemDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    InventoryItemNotFoundError,
    ItemNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    InventoryRepositoryProtocol,
    ItemRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers import ExtendedInventoryMapper
from todo_rpg.domain import ItemHistory
from todo_rpg.domain.exceptions import SkillRequirementsNotMetError


class UseCurrentUserInventoryItemInteractor:
    def __init__(
        self,
        inventory_repo: InventoryRepositoryProtocol,
        item_repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.inventory_repo = inventory_repo
        self.item_repo = item_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, inventory_item_id: UUID) -> InventoryShortWithItemDTO:
        user_id = await self.id_provider.get_current_user_id()
        inventory_item = await self.inventory_repo.get_inventory_item_by_id(
            inventory_item_id
        )
        if inventory_item is None:
            raise InventoryItemNotFoundError()
        if inventory_item.user_id != user_id:
            raise AccessDeniedError()

        item = await self.item_repo.get_item_by_id(inventory_item.item_id)
        if item is None:
            raise ItemNotFoundError()
        unmet_requirements = item.get_unmet_requirements()

        if unmet_requirements:
            raise SkillRequirementsNotMetError(unmet_requirements)

        inventory_item.quantity -= 1
        if inventory_item.quantity == 0:
            await self.inventory_repo.delete(inventory_item)

        item_usage_history = ItemHistory(
            user_id=user_id, item_id=inventory_item.item_id, title=item.title
        )

        self.uow.add(item_usage_history)

        dto = ExtendedInventoryMapper.to_inventory_item_with_item(inventory_item, item)

        await self.uow.commit()

        return dto
