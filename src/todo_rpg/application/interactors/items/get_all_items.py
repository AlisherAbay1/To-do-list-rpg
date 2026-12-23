from todo_rpg.application.dto import ItemDTO
from todo_rpg.application.exceptions import (
    AccessDeniedError,
    UserNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    UserRepositoryProtocol,
)
from todo_rpg.application.mappers.common import ItemMapper


class GetAllItemsInteractor:
    def __init__(
        self,
        repo: ItemRepositoryProtocol,
        user_repo: UserRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ) -> None:
        self.repo = repo
        self.user_repo = user_repo
        self.id_provider = id_provider

    async def __call__(self, limit: int, offset: int) -> list[ItemDTO]:
        user_id = await self.id_provider.get_current_user_id()
        user = await self.user_repo.get_user(user_id)
        if user is None:
            raise UserNotFoundError()
        if not user.is_admin:
            raise AccessDeniedError()

        items = await self.repo.get_all_items(limit, offset)
        dtos = ItemMapper.to_list_dto(items)
        return dtos
