from uuid import UUID

from todo_rpg.application.exceptions import (
    AccessDeniedError,
    ItemNotFoundError,
)
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    ItemRepositoryProtocol,
    UoWProtocol,
)


class DeleteCurrentUserSkillRequirementInteractor:
    def __init__(
        self,
        repo: ItemRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, item_id: UUID, skill_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        item = await self.repo.get_item_by_id(item_id)
        if item is None:
            raise ItemNotFoundError()
        if item.user_id != user_id:
            raise AccessDeniedError()
        await self.repo.delete_requirement(item_id=item_id, skill_id=skill_id)
        await self.uow.commit()
