from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ShopListingNotFoundError,
    ShopTransactionCannotBeCancelledError,
    ShopTransactionNotFoundError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    InventoryRepositoryProtocol,
    ShopRepositoryProtocol,
    ShopTransactionRepositoryProtocol,
    UoWProtocol,
    UserRepositoryProtocol,
)


class CancelTransactionInteractor:
    def __init__(
        self,
        shop_transaction_repo: ShopTransactionRepositoryProtocol,
        inventory_repo: InventoryRepositoryProtocol,
        shop_repo: ShopRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.shop_transaction_repo = shop_transaction_repo
        self.inventory_repo = inventory_repo
        self.shop_repo = shop_repo
        self.user_repo = user_repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, shop_transaction_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        shop_transaction = await self.shop_transaction_repo.get_shop_transaction_by_id(
            shop_transaction_id
        )
        if shop_transaction is None:
            raise ShopTransactionNotFoundError()
        if shop_transaction.user_id != user_id:
            raise AccessDeniedError()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if shop_transaction.item_id is None:
            raise ShopTransactionCannotBeCancelledError()

        inventory = await self.inventory_repo.get_inventory_item_by_item_id(
            shop_transaction.item_id, user_id
        )
        if inventory is None or inventory.quantity <= 0:
            raise ShopTransactionCannotBeCancelledError()

        inventory.quantity -= 1
        user.gold += shop_transaction.price

        if shop_transaction.shop_listing_id:
            shop_listing = await self.shop_repo.get_shop_listing_by_id(
                shop_transaction.shop_listing_id
            )
            if shop_listing is None:
                raise ShopListingNotFoundError()
            shop_listing.quantity += 1

        if inventory.quantity == 0:
            await self.uow.delete(inventory)

        await self.uow.delete(shop_transaction)
        await self.uow.commit()
