from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    InventoryItemNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    InventoryRepositoryProtocol,
    UoWProtocol,
)


class DeleteCurrentUserInventoryItemInteractor:
    def __init__(
        self,
        repo: InventoryRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, inventory_item_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        inventory_item = await self.repo.get_inventory_item_by_id(inventory_item_id)
        if inventory_item is None:
            raise InventoryItemNotFoundError()
        if inventory_item.user_id != user_id:
            raise AccessDeniedError()
        await self.repo.delete(inventory_item)
        await self.uow.commit()
