from todo_rpg.application.dto import ItemDTO
from todo_rpg.application.dto.common.items import ItemCreateDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import ItemMapper
from todo_rpg.domain import Item


class CreateCurrentUserItemInteractor:
    def __init__(
        self,
        repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, dto: ItemCreateDTO) -> ItemDTO:
        user_id = await self.id_provider.get_current_user_id()
        item = Item(user_id=user_id, title=dto.title, description=dto.description)
        output_dto = ItemMapper.to_dto(item)
        self.uow.add(item)
        await self.uow.commit()
        return output_dto
