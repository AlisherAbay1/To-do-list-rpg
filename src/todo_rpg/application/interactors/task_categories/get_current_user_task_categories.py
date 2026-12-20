from todo_rpg.application.dto import TaskCategoryDTO
from todo_rpg.application.interfaces import (
    IdProviderProtocol,
    TaskCategoriesRepositoryProtocol,
)
from todo_rpg.application.mappers.common import TaskCategoriesMapper


class GetCurrentUserTaskCategoriesInteractor:
    def __init__(
        self,
        repo: TaskCategoriesRepositoryProtocol,
        id_provider: IdProviderProtocol,
    ):
        self.repo = repo
        self.id_provider = id_provider

    async def __call__(self) -> list[TaskCategoryDTO]:
        user_id = await self.id_provider.get_current_user_id()
        task_categories = await self.repo.get_current_user_task_categories(user_id)
        dtos = TaskCategoriesMapper.to_list_dto(task_categories)
        return dtos
