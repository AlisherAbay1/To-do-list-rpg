from uuid import UUID

from todo_rpg.application.dto import ShopListingShortWithFitRequirementsDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ItemNotFoundError,
    ShopListingNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    ShopRepositoryProtocol,
)
from todo_rpg.application.mappers import ExtendedShopMapper


class GetCurrentUserShopListingByIdInteractor:
    def __init__(
        self,
        shop_repo: ShopRepositoryProtocol,
        item_repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.shop_repo = shop_repo
        self.item_repo = item_repo
        self.id_provider = id_provider

    async def __call__(
        self, shop_listing_id: UUID
    ) -> ShopListingShortWithFitRequirementsDTO:
        user_id = await self.id_provider.get_current_user_id()

        shop_listing = await self.shop_repo.get_shop_listing_by_id(shop_listing_id)
        if shop_listing is None:
            raise ShopListingNotFoundError()
        if shop_listing.user_id != user_id:
            raise AccessDeniedError()

        item = await self.item_repo.get_item_by_id(shop_listing.item_id)
        if item is None:
            raise ItemNotFoundError()

        dto = ExtendedShopMapper.to_shop_listing_with_fit_requirements(
            shop_listing, item
        )
        return dto
