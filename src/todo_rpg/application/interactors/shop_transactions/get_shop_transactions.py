from todo_rpg.application.dto import ShopTransactionDTO, ShopTransactionFiltersDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ShopTransactionRepositoryProtocol,
)
from todo_rpg.application.mappers import ShopTransactionMapper


class GetShopTransactionsInteractor:
    def __init__(
        self,
        repo: ShopTransactionRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(
        self,
        limit: int,
        offset: int,
        filters: ShopTransactionFiltersDTO,
    ) -> list[ShopTransactionDTO]:
        user_id = await self.id_provider.get_current_user_id()
        shop_transactions = await self.repo.get_shop_transactions_by_user_id(
            user_id, limit, offset, filters
        )
        return ShopTransactionMapper.to_list_dto(shop_transactions)
