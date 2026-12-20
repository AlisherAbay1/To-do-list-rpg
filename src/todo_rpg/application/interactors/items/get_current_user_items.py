from todo_rpg.application.dto import ItemDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
)
from todo_rpg.application.mappers.common import ItemMapper


class GetCurrentUserItemsInteractor:
    def __init__(
        self, repo: ItemRepositoryProtocol, id_provider: IdProviderProtocol
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(
        self, limit: int, offset: int, include_deleted: bool
    ) -> list[ItemDTO]:
        user_id = await self.id_provider.get_current_user_id()
        items = await self.repo.get_items_by_user_id(
            user_id, limit, offset, include_deleted
        )
        dtos = ItemMapper.to_list_dto(items)
        return dtos
