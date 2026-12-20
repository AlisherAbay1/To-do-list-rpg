from todo_rpg.application.dto import ShopListingShortDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ShopRepositoryProtocol,
)
from todo_rpg.application.mappers import ShopMapper


class GetCurrentUserShopListingsInteractor:
    def __init__(
        self, repo: ShopRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[ShopListingShortDTO]:
        user_id = await self.id_provider.get_current_user_id()

        shop_listings = await self.repo.get_shop_listings_by_user_id(
            user_id, limit, offset
        )

        dtos = ShopMapper.to_short_list_dto(shop_listings)
        return dtos
