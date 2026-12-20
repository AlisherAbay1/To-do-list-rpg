from uuid import UUID

from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskCategoriesRepositoryProtocol,
    UoWProtocol,
)


class DeleteCurrentUserTaskCategoryByIdInteractor:
    def __init__(
        self,
        repo: TaskCategoriesRepositoryProtocol,
        id_provider: IdProviderProtocol,
        uow: UoWProtocol,
    ) -> None:
        self.repo = repo
        self.id_provider = id_provider
        self.uow = uow

    async def __call__(self, task_category_id: UUID) -> None:
        user_id = await self.id_provider.get_current_user_id()
        await self.repo.delete_current_user_task_category_by_id(
            task_category_id, user_id
        )
        await self.uow.commit()
