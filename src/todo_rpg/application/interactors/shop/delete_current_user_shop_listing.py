from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ShopListingNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ShopRepositoryProtocol,
    UoWProtocol,
)


class DeleteCurrentUserShopListingInteractor:
    def __init__(
        self,
        repo: ShopRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, shop_listing_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()

        shop_listing = await self.repo.get_shop_listing_by_id(shop_listing_id)
        if shop_listing is None:
            raise ShopListingNotFoundError()
        if shop_listing.user_id != user_id:
            raise AccessDeniedError()

        await self.repo.delete(shop_listing)
        await self.uow.commit()
