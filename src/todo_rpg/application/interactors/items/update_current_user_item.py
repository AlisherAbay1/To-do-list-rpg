from uuid import UUID

from todo_rpg.application.dto import ItemDTO, ItemUpdateDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ItemNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    UoWProtocol,
)
from todo_rpg.application.mappers.common import ItemMapper
from todo_rpg.domain.sentinel_types import Unset


class UpdateCurrentUserItemInteractor:
    def __init__(
        self,
        repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, item_id: UUID, dto: ItemUpdateDTO) -> ItemDTO:
        user_id = await self.id_provider.get_current_user_id()
        item = await self.repo.get_item_by_id(item_id)
        if item is None:
            raise ItemNotFoundError()
        if item.user_id != user_id:
            raise AccessDeniedError()

        if not isinstance(dto.title, Unset) and dto.title is not None:
            item.title = dto.title
        if not isinstance(dto.description, Unset):
            item.description = dto.description

        output_dto = ItemMapper.to_dto(item)

        await self.uow.commit()

        return output_dto
